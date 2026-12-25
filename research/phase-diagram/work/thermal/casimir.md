# 有序温度的周期压强常数项与磁化偏差

三维最近邻单位球面，$N\ge2$，逆温度在有序集内任一紧区间 $J$。采用[同一周期盒内的小场估计](finite.md)，$L$ 为二次幂，$V=L^3$，$Z_L(\beta,h)$ 为单位球面概率先验下的周期配分，$p(\beta,h)$ 为体压强。写 $m=m_*(\beta)$、$\rho$ 为零场刚度、$A=m^2/\rho$、$B=|V^{-1}\sum s_i|^2$。以下为研究推导，待复核。

## 结论

记 $d=(N-1)/2$、$c_N=2^{(N-3)/2}\Gamma(N/2)/\sqrt\pi$，以及只依赖立方体的常数
$$
 \begin{aligned}
        G(t)&=\sum_{n\in\mathbb Z^3\setminus\{0\}}
                    \frac{e^{-|n|\sqrt t}}{4\pi |n|},\qquad t>0,\\
        g_\square&=\lim_{t\downarrow0}(G(t)-1/t),\\
        C_\square&=\lim_{t\downarrow0}
                   \left(\log t+\int_t^\infty G(v)\,dv\right).
 \end{aligned}
$$
有 $g_\square<0$。存在 $\eta>0$，在 $J$ 上一致有
$$
 \boxed{\begin{aligned}
      \log Z_L(\beta,0)-V p(\beta,0)
           &=d\log(\rho L)+d C_\square-\log c_N+O(L^{-\eta}),\\
      \mu_0 B&=m^2-(N-1) A g_\square/L+O(L^{-1-\eta}).
 \end{aligned}}                                                       \tag{1}
$$
特别是有限立方环面上的磁化平方均值在充分大尺寸严格高于体磁化平方。第一式要保留零场方向的积分，省去它将丢失 $\log(\rho L)$。这将[原来的周期压强上界](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/thermal.md#周期有序相的压强误差小于二次幂一个正幂次)推进到常数项。本页没有对余项作温度微分。

## 立方体的核

写 $\Theta(s)=\sum_{n\in\mathbb Z^3} e^{-4\pi^2 |n|^2s}$。Poisson 求和及正高斯积分给
$$
 \begin{aligned}
         G(t)&=\int_0^\infty e^{-ts}
                          [\Theta(s)-(4\pi s)^{-3/2}]\,ds ,\\
       -G'(t)&=\sum_{n\in\mathbb Z^3}
                   \frac1{(4\pi^2|n|^2+t)^2}-\frac1{8\pi\sqrt t} .
 \end{aligned}                                                       \tag{2}
$$
首行括号减一后可积，在零端有界，在无穷端为 $O(s^{-3/2})$。因此 $G(t)=1/t+g_\square+O(\sqrt t)$，且两个极限都存在。括号严格小于一。事实上写 $u=4\pi s$，$u\ge1$ 时
$$
        \sum_{n\ne0}e^{-\pi u |n|^2}
           \le e^{-\pi(u-1)}\left[\left(1+\frac{2e^{-\pi}}{1-e^{-\pi}}\right)^3-1\right]
                  <u^{-3/2}.
$$
$0<u<1$ 时用同一估计于倒数并作 Poisson 求和。故 $g_\square<0$。

## 纵向响应的离散主项

取任意充分小的固定 $\delta>0$，场区间为 $h_\pm=L^{-2\pm\delta}$ 两端之间。在本节及下一节，$O(\delta)$ 只含与 $J,N$ 有关的固定倍数，$\epsilon>0$ 可任意取小。写 $M_L=V^{-1}\partial_h\log Z_L$，$M=\partial_h p$，$Q(k)$ 及 $P_\parallel(k)$ 分别为有限图横向与纵向中心化谱。

先说明横向谱在整个区间内的粗近似，
$$
    \left|Q(k)-\frac{A}{|k|^2+mh/\rho}\right|
                       \le C_\epsilon L^{4/3+O(\delta)+\epsilon}.    \tag{3}
$$
用[实场下的中心化频带](finite.md#实倾斜下的矩)在 $h t S$ 倾斜，$S$ 是 $Y$ 的格频余弦或正弦和。置 $F_n(t)=V^{-1}\mu_t\widetilde D_n(t)$。由该文 (2)–(4)，对 $n<L$ 和 $|t|\le L^{-4\delta}$，
$$
           |F_n(t)|\le C/n,\qquad
       |F_n'(t)|\le C_\epsilon L^{-1+2\delta+\epsilon}\sqrt n .
$$
首式将测试写为子块均值减父块均值的平方和。第二式显式微分中心的一项均值为零，只须用 $h V^{-1}\operatorname{Cov}_{\mu_t}(S,\widetilde D_n(t))$。顶层改读 $V|\overline\xi|^2/2$，其中 $\xi_i=s_i-\mu_t s_i$，只需 $|F_L(t)|\le C L^{-1+\delta}$。

合计各层，恰等于 $(1-V^{-1}\sum_i|\mu_t s_i|^2)/2$。同[实轴插值及相位合计 (6)、(7)](finite.md#在有限图直接估谱导数)，对二阶导数逐层取界。与该文不同，这里没有插入能量，故
$$
     h^2|Q(k)^2+M_L\partial_h Q(k)|
       \le C_\epsilon L^{8\delta+\epsilon}
           \left(L^{-1+\delta}+\sum_{n<L}\min(1/n,L^{-1+2\delta+\epsilon}\sqrt n)\right)
       \le C_\epsilon' L^{-2/3+O(\delta)+2\epsilon} .
$$
和按二次幂。上端 $h_+$ 由[体横向倒数 (1)](inverse.md#结论)及[有限盒比较](spectrum.md#从有限周期传到体谱)有 (3)，实际可用 $C_\epsilon L^{1+\epsilon}$。主项 $Q^*$ 满足 $\partial_h Q^*=-(Q^*)^2/m$。相减后线性系数模至多 $(Q+Q^*)/M_L\le C/h$，又 $M_L-m=O(L^{-1+3\delta})$，见[有限图 (5)](finite.md#在有限图直接估谱导数)。从上端反向积分只另付 $(h_+/h_-)^C$，得 (3)。

再证
$$
 \partial_h M_L=
    \frac{N-1}{2m^2 V}\sum_k \frac{A^2}{(|k|^2+mh/\rho)^2}
                              +O_\epsilon(L^{6/7+O(\delta)+\epsilon}). \tag{4}
$$
用全部 $D_n$ 加最后一级 $D_L=V|\overline s-M_L e_T|^2/2$，有 $M_L[T_\Sigma]= -\sum_n [D_n]$。同[纵向响应的平方积分](temperature.md#纵向响应的平方积分)，将右侧取方差并除以 $V$。配对项为
$$
         V^{-1}\sum_k[(N-1)Q(k)^2+P_\parallel(k)^2]/2 .
$$
在 $n,l$ 两级间，余下的四阶累积量贡献至多
$$
            C_\epsilon L^{O(\delta)+\epsilon}
                 \min\left(\sqrt{nl},\frac{L^6}{n^3l^3}\right)
            \le C_\epsilon L^{6/7+O(\delta)+\epsilon}.
$$
第二项用[四阶圆盘 (3)](shell.md#带有频率的四阶界)的同一证明，任意四条 Fourier 腿的四阶量至多 $CV h^{-3}$，用各分量有界及场单位的锥管即可。再用每级乘子归一和为至多 $n^{-3}$。第一项对总协方差用 (2) 的矩估计，指[有限尺寸读数](finite.md#实倾斜下的矩)，顶层的二阶范数至多 $C L^{2+\delta}$。对各级配对项用 $w_n\le C\min(1,n^2|k|^2)$ 以及非零频的两个谱至多 $C/|k|^2$，故每点代价至多 $C\min(n,l)$。若两级都是顶层，零模另付 $C/(V h^2)$，也在所需范围内。

由有限图 (5) 及非零频红外界，$V^{-1}\sum P_\parallel^2\le C L^{1/2+O(\delta)}$，按 $|k|=L^{-1/2}$ 分开即可。$Q$ 与 $Q^*$ 的平方和之差先在 $|k|\le L^{-2/3}$ 上用 (3) 乘 $Q+Q^*$，后者在该区的归一和至多 $C(L^{-2/3}+1/(Vh))$。高频的两份平方各自至多 $C L^{2/3}$。故总误差至多 $C_\epsilon L^{2/3+O(\delta)+\epsilon}$。把 $M_L$ 换成 $m$ 也足够，得到 (4)。

## 与体量作差后积分

记 $t=mhL^2/\rho$，$t_\pm=mh_\pm L^2/\rho$，$D_L(h)=\log Z_L(\beta,h)-Vp(\beta,h)$。存在固定 $c_1>0$，取足够小的 $\delta$ 后在整个场区间有
$$
 \boxed{\begin{aligned}
       M_L(h)-M(h)&=-\frac{d A}{mL}G(t)+O(L^{-1-c_1}),\\
                     D_L(h)&=d\int_t^\infty G(v)\,dv+O(L^{-c_1}).
 \end{aligned}}                                                       \tag{5}
$$
确实，(4) 用 $k=2\pi n/L$，将 $n$ 的和扩大到 $\mathbb Z^3$ 只多 $O(1)$ 误差。由[体纵向系数 (1)](temperature.md#结论)，对任一固定 $0<c_2<1/7$ 有
$$
   \partial_h M=\frac{d A^2 L}{m^2}\frac1{8\pi\sqrt t}
                            +O(L^{1-c_2+O(\delta)}).
$$
所以 (2) 给 $\partial_h(M_L-M)=-d A^2 L G'(t)/m^2+O(L^{1-c_2+O(\delta)+\epsilon})$。在 $h_+$，$M_L-M$ 及 $D_L$ 比任意固定负幂都小。前者用有限盒比较。后者用[有场热迹及加倍 (3)、(4)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/thermal.md#二从远端到有场压强)，整个加倍列均有 $l\sqrt{h_+}\ge l^{\delta/2}$，故误差以任意负幂可和。又 $G(t_+)$ 及其在 $t_+$ 以后的积分指数小。积分一次及再乘 $V$ 积分一次即得 (5)，因为 $\partial_h t=mL^2/\rho$、$A\rho=m^2$。每次积分的场宽至多 $L^{-2+\delta}$，故两次的额外 $L^\delta$ 都可吸收进严格幂次。

## 处理方向积分

记 $H=hV$、$H_-=L^{1-\delta}$，$\mu_H$ 采用[模长重权](nodal.md#只改变全图平均的模长权)的记号。在 $h_-$，$G(t_-)=1/t_-+g_\square+O(\sqrt{t_-})$ 及 $M(h_-)=m+O(\sqrt{h_-})$ 给出
$$
      M_L(h_-)=m-d/H_--d A g_\square/(mL)+O(L^{-1-\eta_1})
$$
对某个 $\eta_1>0$ 成立。利用
$$
         a_{H_-}:=\mu_{H_-}B
           =M_L(h_-)^2+(N-1)M_L(h_-)/H_-+P_\parallel(0)/V
$$
及 $P_\parallel(0)/V=O(L^{-2+2\delta})$，两个 $1/H_-$ 项相消。对 $0\le H\le H_-$ 有 $|\partial_H a_H|\le C L^{-2}$，见[式 (4)–(5)](nodal.md#只改变全图平均的模长权)。故在该全段
$$
                    a_H=m^2-(N-1) A g_\square/L+O(L^{-1-\eta}) .
$$
这里及下文 $\eta$ 可反复取小，仍严格为正。特别 $(1)$ 的第二行成立。

对 $0\le H\le H_-$，$\mu_H\overline T=\mu_H f_H(B)=m l(Hm)+O(L^{-1})$。这是用[单方向函数](nodal.md#只改变全图平均的模长权)的导数界和[模长涨落](round.md#结论)，$l=\Phi'/\Phi$。积分给出
$$
  \log Z_L(\beta,h_-)-\log Z_L(\beta,0)=\log\Phi(m H_-)+O(L^{-\delta}).
$$
单点积分在正实无穷远为 $\Phi(x)=c_N e^x x^{-d}(1+O(1/x))$，将横截面密度换元 $y=x(1-T)$ 后分 $y\le x$ 和 $y>x$ 即得，后一段只给指数小相对误差。体量满足 $V[p(\beta,h_-)-p(\beta,0)]=mH_-+O(L^{-3\delta/2})$。故
$$
  D_L(0)=D_L(h_-)+d\log(m H_-)-\log c_N+O(L^{-\eta}).
$$
代入 (5) 的第二式，积分等于 $-\log t_-+C_\square+O(t_-)$。因 $m H_-/t_-=\rho L$，得 (1) 第一行。

## 零场的实际变温

令
$$
         R_L(\beta)=\log Z_L(\beta,0)-\tfrac18\log Z_{2L}(\beta,0).
$$
由三次加倍的热迹比较，$R_L\ge0$。取任何两个有序点 $a,b$，无需属于同一分支，有
$$
 \boxed{\quad
  \lim_{L\to\infty}\int_a^b
      [\mu_{\beta,0,L} U_L-\tfrac18\mu_{\beta,0,2L} U_{2L}]\,d\beta
        =\lim_{L\to\infty}(R_L(b)-R_L(a))
        =\frac{7(N-1)}{16}\log\frac{\rho_b}{\rho_a}.
     \quad}                                                          \tag{6}
$$
沿二次幂取极限。此处只用了两端的渐近式。由[零磁化与刚度同时消失](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md#三维球面模型中剩余刚度与磁化同时消失)及连续性，若 $a$ 所在有序分支有有限右端 $r$，先取上式的尺寸极限再令 $b\uparrow r$，两个周期盒的实际能量差积分必趋于负无穷。这里没有体压强导数项，也没有除以小磁化。仍缺的是对此类区间的一致单侧下界；逐温度的 $R_L\ge0$ 没有给出这个比较。
