# 只按根的序号选取一个正权温度平均

研究推导，待复核。三维最近邻单位球面，固定 $N\ge2$，严格零场，所有偶边长 $L$。写 $d=(N-1)/2$。$F$ 是[整盒第一分量的特征函数](stationary.md)，$u_j$ 为相邻正零点间的第 $j$ 个驻点，$\phi,p_j$ 为单球面分量的相应函数及驻点。记
$$
                D=\partial_\beta,\qquad H_j=D\log|F(u_j)|.
$$

## 全温度判别

任取固定
$$
              0<p<\min(1,1/d),\qquad
     \mathscr A_L=\frac1L\sum_{j=1}^L
                           \left|\frac{F(u_j)}{\phi(p_j)}\right|^p .
$$
这里按整数序号读前 $L$ 个波谷和波峰，既不按磁化率定位，也不需在相界选择临界指数。对 $s>0$ 令
$$
     a_p(s)=\int_0^1
            \prod_{n\in\mathbb Z^3\setminus\{0\}}
             \left(1+\frac{\pi^2 t^2}{s^2(4\pi^2|n|^2)^2}\right)^{-pd/2}
                  dt,\qquad a_p(0)=0 .
$$
$a_p$ 严格递增，$a_p(s)\sim c_p s$ 当 $s\downarrow0$，其中 $0<c_p<\infty$。确实换元 $t=s u$ 后只取固定充分多个非零频率即有可积控制。

在任意正紧温区，令 $K=\mathbb E W^2$ 为一根时间绕数方差，$\rho$ 是体刚度，零磁化处取零。则一致地有
$$
 \boxed{\begin{aligned}
       \mathscr A_L&\longrightarrow a_p(\rho(\beta)),\\
       \mathscr A_L&\le C\left(\frac{1+K}{L}\right)^c
                                  \quad\text{某个 }c>0 .
 \end{aligned}}                                                      \tag{1}
$$
特别地，$\mathscr A_L$ 趋零当且仅当 $m_*=0$。这是将[固定频带的导数平方积分](coincidence.md#不用模长的读数)改为按**序号**取样。难点是小磁化时第 $j$ 个根的频率不一定与 $j$ 同阶。下面不作这项假设。

## 实际最近邻热速度

对每个有限盒，若
$$
              w_{j,L}=\frac{|F(u_j)/\phi(p_j)|^p}
                       {\sum_{i=1}^L |F(u_i)/\phi(p_i)|^p},
$$
则 $w_{j,L}>0,\ \sum_jw_{j,L}=1$，有
$$
       \boxed{\qquad D\log\mathscr A_L
                       =p\sum_{j=1}^L w_{j,L} H_j .\qquad}          \tag{2}
$$
每项 $H_j$ 是[虚场驻点下的近邻读数](stationary.md#立方环面的纵向二点) $3V(G_j(e_1)-G_0(e_1))$。没有根位置导数项。若 $\beta_a<\beta_b$，$m_*(\beta_a)>0,\ m_*(\beta_b)=0$，则
$$
     \int_{\beta_a}^{\beta_b}\sum_{j=1}^L w_{j,L} H_j\,d\beta
           \le -c'\log\frac{L}{1+K(\beta_b)}
                         +O_{\beta_a,\beta_b}(1)\longrightarrow-\infty .
                                                                    \tag{3}
$$
只须将 (1) 两端取对数，使用[零磁化绕数上界](spread.md#反集中与最低格频)。由此正权平均的局部可积下界就足以排除重入。它与[首驻点判据 (7)](gap.md#一枚驻点的重入检验)的区别是这里的 $H_j$ 只作概率平均，不再除以 $L^{-2}$ 阶的小缺口。未得到此下界。

## 磁化率归一坐标只用于证明

记 $b=\mathbb E|M|^2$，$M=\bar s$，$X=|M|/\sqrt b$，置
$$
       f(z)=F(z/(V\sqrt b))=\mathbb E\phi(z X),\qquad
       x_j=V\sqrt b\,r_j,\qquad y_j=V\sqrt b\,u_j .
$$
$x_j$ 为正根，$x_j<y_j<x_{j+1}$。由[切线估计](gap.md#单球面曲线)知 $x_1\ge q_1$。单球面 $|\phi(p_j)|\asymp_N j^{-d}$，见[球面端点公式](envelope.md#逐根识别)。对任一固定 $0<\alpha<\min(d,1)$，$R\ge1$，$z,v\in[R,2R]$，有
$$
 \begin{aligned}
          |f^{(k)}(z)|&\le C_k R^{-d}\quad(k\ge1),\\
          |f(z)|&\le C_\alpha R^{-d+\alpha},\\
          |f(z)-f(v)|&\le C_\alpha R^{-d}|z-v|^\alpha .
 \end{aligned}                                                       \tag{4}
$$
由[半径的负矩](../../../ising-to-o-n/work/non-gaussianity/cascade/radius.md)，$\mathbb E X^{-a}\le C_a$ 对每个 $a<d$ 成立。前两行即由此及正矩界。第三行对每个 $X$ 先用 $C(RX)^{-d}\min(1,|z-v|X)$，再插值求期望。

令
$$
       S_R=R^{-1}\int_0^\infty e^{-z^2/R^2} z^{2d}|f'(z)|^2\,dz,
                       \qquad r=\sqrt{(1+K)/L}.
$$
有某个正数 $\xi<1/2$ 使
$$
            S_R\le C\left(R^{-1/2}+
                            [r(1+L/R)]^\xi\right).                 \tag{5}
$$
事实上[高斯积分式 (4)](coincidence.md#不用模长的读数)取 $k=1$，仅把积分尺度 $L$ 换成 $R$，误差成为 $O(R^{-1/2})$。两份独立的 $X,X'$ 给主项
$$
                 C_N\mathbb E (XX')^{1-d}
                              e^{-R^2(X-X')^2/4}.
$$
权在某个大于一次的绝对矩上一致有界。对指数项，给定 $X'$，若 $|R(X-X')|\le t$，则 $|X^2-(X')^2|\le 2t X'/R+t^2/R^2$。用[整盒窗口 (1)](shell.md#结论)，再对 $X'$ 及高斯尾积分得 $\mathbb E e^{-R^2(X-X')^2/4}\le C_\zeta [r(1+L/R)]^\zeta$。按 Hölder 缩小指数即得 (5)。

## 频率与序号不匹配的两端

记 $A_R=L^{-1}\sum |F(u_j)/\phi(p_j)|^p$，仅取 $1\le j\le L,\ y_j\in[R,2R)$，$R$ 沿二次幂。则
$$
 \boxed{\qquad
         A_R\le C\min\left\{(R/L)^{1-dp},
                              (L/R)^{(d-\alpha)p}\right\}.
        \qquad}                                                     \tag{6}
$$
先取每个波瓣 $[x_j,x_{j+1}]$ 都在该频段内的项，其余至多两个，用 (4) 的第二行即可。为证首个上界，取固定整数 $m$ 使 $mp\ge1$，将完整波瓣按相继 $m$ 个一组。若一组总长度 $l\le1$，该组内有至少 $m$ 个不同零点。由 $m$ 次实插值余项与 (4)，每个驻点的 $|f(y_j)|\le C_m R^{-d}l^m$。若 $l>1$，则从本组任一根出发用 (4) 末行给 $C_\alpha R^{-d}l^\alpha$。两者的 $p$ 次方均至多 $C R^{-dp}l$。所有组的长度之和至多 $R$，剩下不足一组的仍用 (4) 第二行。最后乘 $C L^{dp-1}$ 即得。

为证第二个上界，给每个完整波瓣用其长度 $l_j$ 作 (4) 末行中的距离上界。因 $\sum l_j\le R$ 且至多 $L$ 项，有 $\sum l_j^{\alpha p}\le L^{1-\alpha p}R^{\alpha p}$，乘 $C L^{dp-1}R^{-dp}$ 即得。这里选小的正分数次幂是为了同时允许频率很低时的过密零点和频率很高时的稀疏零点。

## 中间频段

对完整波瓣有 $\sum |f(y_j)|\le\int_R^{2R}|f'(z)|\,dz\le C R^{1-d}\sqrt{S_R}$。用 $p<1$ 的幂平均，仍对跨边界的两项用 (4) 第二行，得
$$
             A_R\le C (R/L)^{(1-d)p}\, S_R^{p/2}
                       +C L^{dp-1} R^{(-d+\alpha)p}.                \tag{7}
$$
当 $r$ 有正下界时 (6) 求和即可。否则取充分小的固定 $0<\tau<1$，只留 $Lr^\tau\le R\le Lr^{-\tau}$，两端其余部分用 (6) 按几何级数求和，代价至多 $C(r^{\tau(1-dp)}+r^{\tau(d-\alpha)p})$。在保留段，$r\ge L^{-1/2}$，(5) 给 $S_R\le C r^{(1-\tau)\xi}$。于是 (7) 两项分别至多
$$
           C r^{(1-\tau)\xi p/2-\tau |1-d|p},\qquad
           C r^{2(1-\alpha p)-\tau(d-\alpha)p}.
$$
先固定 $p,\alpha,\xi$ 再取 $\tau$ 足够小，两个指数都严格正。保留段只含 $O(1+|\log r|)$ 个二次幂，缩小正指数即可吸收。这证明 (1) 的第二行，以及所有趋向零磁化点的温度列上的第一行。

在有序紧区间，按[位置与振幅 (2)](envelope.md#序号到边长尺度)及[全偶宽度矩输入](pair.md#全偶宽度的矩输入)，待平均的各项与 $|A_\rho(\mathrm i\pi j/L)|^p$ 一致相差 $o(1)$。该振幅公式的零阶推导只需整盒模长分布及固定矩。Riemann 求和给 (1) 首行，再用刚度连续及紧性。式 (2) 则只用有限盒逐项微分。
