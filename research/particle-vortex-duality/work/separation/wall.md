# 一项自由环压强使原格单磁首态保留

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY。只假设 $\beta_c=\beta_\chi$ 的[标准柱曲率](../thermal/strip.md#较远标准柱)一致有界。令 $b\in[\beta_c/2,\beta_c]$，$m=m_{\rm ax}(b)$，$r$ 是充分大的整数，$rm\le C_0$。用临界单位 $v_r^2=r^{-3}\sum_{Q_r}G_c$，实际轴点积 $g(n)=G_b(n e_1)$。以下检验借用[带孔自由环](../../../ising-to-o-n/work/xy-cft/stress/press.md#一个压强)的几何，不需磁共形、应力或投影取等。

在 $L=Q_{8r}\setminus Q_{\lfloor r/8\rfloor}$ 自由图，取 $I=Q_r\cap L$、$C=\partial Q_{8r}$。在 $Q_{6r}\setminus Q_{2r}$ 加非负第一色外场 $h$，约定 $\sum_i h_i\le H/v_r$，$H\ge1$。以 $+$ 表全部角固定为零的 Haar 密度，测量
$$
  \mathcal P_b(r,h)=
       \log\frac{\Pr_{L,b,h}(I+,C+)}{\Pr_{L,b,h}(I+)\Pr_{L,b,h}(C+)} .
$$
存在只依赖柱上界和 $C_0$ 的 $\epsilon_*>0$，与 $H$ 无关。若 $\mathcal P_b(r,h)\le\epsilon_*$，则

* 对 $m>0$，[真实层原子](../mass/inversion.md#整层谱的原子)满足
  $$
         \boxed{\qquad a(b)\ge c H^{-2} r^2 v_r^2 .\qquad}           \tag{1}
  $$
  当 $rm$ 另有正下界时，$a(b)\asymp_H r^2 v_r^2$、$\chi(b)\asymp_H X_r$。
* 对所有 $0\le rm\le C_0$，有一致的长距离下界
  $$
         \boxed{\qquad
     \frac{g(n)}{v_r^2}\ge
       \frac{c_H\, e^{-mn}}{(1+n/r)^4\log^4(2+mn)}
                                   \qquad(n\ge r).
         \qquad}                                                     \tag{2}
  $$
  若 $r\asymp R$，$Rm\to\mu<\infty$ 且 $H$ 有界，则任何以 $v_R$ 定标的磁场极限均有非零分离二点，磁可见质量 $M=\mu$。特别包括 $\mu=0$。

另外，在[热单标条件](../thermal/block.md)和 $0\le(\beta_c-b_R)T_R\le L_0$ 下，只在**临界**检验一次即可。若某个 $H$ 和非负场列满足
$$
       \max_i h_i^{(r)}\le H/(r^3v_r),\qquad
           \limsup_{r\to\infty}\mathcal P_{\beta_c}(r,h^{(r)})
                                                <\epsilon_*/2,      \tag{3}
$$
则在 $r=\lfloor\delta R\rfloor$ 上有 (1)–(2)，$\delta>0$ 只须充分小且固定。只沿给定 $R$ 列时，(3) 也只需在这样的一个比例上成立。这里不另加 $v_s/v_l$ 的幂次输入，$T_R=R^3p_R$，$d_0<2$。未证明原格在某个固定剂量达到门槛。

## 把两端任意接回

先在全格或充分大自由图中工作，允许在 $Q_{256r}$ 外给一组远点接上一枚自由角 $y$，强度任意。$y$ 也可直接为该区域外的一枚普通点。对 $|F|,|G|\le1$ 的两份取负角偶的测试，分别支在 $Q_{\lfloor r/16\rfloor}$ 和 $Q_{160r}$ 外。则
$$
             |\operatorname{Cov}_h(F,G)|
                      \le C\big(e^{\mathcal P_b(r,h)}-1\big).        \tag{4}
$$
常数与场和远端的接线强度无关。特别允许 $G$ 读 $y$。

说明外场已经加在环上时的换权。在挖孔的 $Q_{128r}$ 自由图中写 $q_h$。由[压强到两个有界读数 (2)](../../../ising-to-o-n/work/xy-cft/stress/press.md#从压强到两个任意有界读数)，$q_h$ 上的
$$
              U=Q_r\setminus Q_{\lfloor r/2\rfloor},\qquad
              V=Q_{64r}\setminus Q_{32r}
$$
之间已有 (4)。所用证明只需全角最大性及标准柱上界，故任何 $b\le\beta_c$ 均可。零场时先把内洞补回得 $\pi$，再把外侧及远端接回得 $p$。在 $U$ 上令 $d=d\pi_U/dq_U$，$f=d E_\pi[F;U\in\cdot]/dq_U$。在 $V$ 上令 $\rho=dp_V/d\pi_V$，$g_1=d E_p[G;V\in\cdot]/d\pi_V$。均为偶函数，$|f|\le d\le C$，$|g_1|\le\rho\le C$，由[两端换权](../../../ising-to-o-n/work/xy-cft/stress/press.md#单磁不可见和双磁因式分解)。远端接线时对两次切口可以另把星边端点作为保留记录，估计曲率时接入共同端，星边即为常数。

由近邻分隔，$p_h$ 下的 $1,F,G,FG$ 的期望依次是 $q_h$ 下 $d\rho,f\rho,dg_1,fg_1$ 的期望除以 $D=E_{q_h}(d\rho)$。且 $D=E_p e^{\sum h_i X_i}/E_q e^{\sum h_i X_i}\ge1$，$X_i=\cos\theta_i$。这是增边 Ginibre。将四项各自换成边缘均值的乘积，主项的二阶行列式为零，得 (4)。硬接线用星边强度趋于无穷。

## 只吸收一个更大的硬端

在实际零场图上记 $M_A(y)=E[X_y\mid +_A]$，$s=\lfloor r/256\rfloor$，$A=Q_s$。在 $\partial Q_{5s}$ 上取
$$
      F=\frac{p_{A\mid\partial Q_{5s}}(+)}{p_A(+)} .
$$
它的上界是固定常数，由[局部钉扎密度](../mass/fixed.md#平面命中和全对齐)，曲率只需小端到局部壳。$E_h F\ge1$ 由正纵场单调及钉扎极限得到。在 $Y=\partial Q_{200r}$ 上取 $G=E[X_y\mid Y]$。条件核在加 $h$ 后不变，且由[全角比较](../../../ising-to-o-n/work/xy-cft/separated/outer.md#首次到达共同外点)有
$$
                      |G|\le M_{Q_{200r}}(y).
$$
$F,G$ 均为取负角偶。先增正场，再用 (4)，得
$$
 \begin{aligned}
   M_A(y)&\le E_{+_A,h}X_y
            =\frac{E_h[FG]}{E_h F}
            \le E_h X_y+\eta M_{Q_{200r}}(y),\\
   E_h X_y&\le \tfrac12\sum_i h_i E_0[s_i\cdot s_y],
       \qquad\eta=C(e^{\mathcal P_b(r,h)}-1).
 \end{aligned}                                                       \tag{5}
$$
第二行只用[正场与分离源](../../../ising-to-o-n/work/lee/response.md#正场与分离源)的横向 Ward 式及横向二点随纵场不增。

下文只用 (5)。把 $Q_{200r}$ 覆盖以至多 $N_0$ 个 $x_j+A$，中心在 $Q_{200r}$，$N_0$ 是绝对常数。同一[分离源次可加性](../../../ising-to-o-n/work/lee/response.md#正场与分离源)取硬场极限给
$$
                      M_{Q_{200r}}(y)\le\sum_j M_{x_j+A}(y).         \tag{6}
$$
若 $y$ 接到另一块 $B$ 且取硬接线，左侧即 $Q_{200r},B$ 分别接成两个自由角的点积 $\tau(Q_{200r},B)$。由对称性，(6) 对接线点积的两端都适用。

## 原格层原子

设 $m>0$。先在每一个格距送 $n\to\infty$。令 $H_n=\sum_{z\in\mathbb Z^2}G_b(n,z)$，$a=\lim e^{mn}H_n>0$，并记
$$
             W=\limsup_{n\to\infty}
                   \frac{e^{mn}}{\sqrt a}\sum_z M_A(n,z).
$$
有 $c s\le W<\infty$。下界用 $A$ 内的一块时间零方片及[平面命中 (4)](../mass/fixed.md#平面命中和全对齐)。上界可用[零动量反射 (5)](../mass/fixed.md#一个固定向量同时控制所有时间)，只需将该处的局部密度换成这里的 $F-1$，固定格距允许常数依赖 $m$。也可将 $A$ 分到单点，用 (6) 的同一证明直接得有限上界。

在 (5)–(6) 横向求和后同样取极限。第一项至多付 $C H e^{6mr}\sqrt a/v_r$，较大硬端至多付 $N_0 e^{200mr}W$。因此
$$
                  c s\le W\le C H\sqrt a/v_r
                                  +\eta N_0 e^{200 C_0} W .
$$
取 $\eta N_0 e^{200 C_0}\le1/2$ 即得 (1)。若 $rm$ 有正下界，另用 $a\coth(m/2)\le\chi(b)\lesssim X_r$，见[整层尾界](../mass/limit.md#同一格距和磁单位)。

## 任意距离的下界

这里不需要 $m>0$。用 $e_1$ 作时间。对 $n\ge r$，令
$$
        U_n=\sup_z M_A(n,z)/v_r,\qquad
        V_n=\sup_z \tau(A,(n,z)+A).
$$
两列均一致有界，第一列用距点至少 $r/2$ 的一臂界。令 $\mathcal S f(n)=\max_{|j-n|\le200r} f(j)$。对 $n\ge 300r$，(5)–(6) 先用普通点，再用接至远端小块的硬角，给出
$$
      U_n\le C H\,\mathcal S(g/v_r^2)(n)+\eta N_0\mathcal S U(n),
      \qquad
      V_n\le C H\,\mathcal S U(n)+\eta N_0\mathcal S V(n).            \tag{7}
$$
第一式用横向坐标压缩，第二式右端的普通点到硬角即单端磁化。近端平移与远端平移均按相对坐标读。

取 $B=C_0+2$ 和 $C_1\ge1$ 使 $g(r)\le C_1 v_r^2$。序列
$$
             P_n=\max\{g(n)/(C_1v_r^2),\,e^{-B(n/r-1)}\}
                            \qquad(n\ge r)
$$
不增、对数凸，$P_r=1$，由轴向反射正性。因此每个相邻对数差至少 $-B/r$，$\mathcal S P(n)\le e^{200B}P_n$。令门槛足够小使 $\eta N_0 e^{200B}\le1/2$。则
$$
                    U_n\le C H P_n,\qquad V_n\le C H^2 P_n.        \tag{8}
$$
确实在 $r\le n<300r$ 用固定大常数便得。代入 (7)，先对第一式再对第二式取相对于右侧上盖的正部差的全局上确界，均至多为其自身的 $\eta N_0$ 倍。这里只取绝对差，不需先有比值的有限上界。

反过来，取 $k=\lceil n\log(2+mn)\rceil$，在时间 $0,n$ 各取横向 $[-4k,4k]^2$ 的一片，记 $D,D'$。由[带荷平面片的两端接线 (3)](../thermal/plate.md#荷一角的下界)中两个标签的点积下界，硬接线只更大。再用[有限横宽比较 (1)](../thermal/strip.md)，得
$$
    \tau(D,D')\ge e^{-(n+2)E_b(k)}
      \ge \exp\{-m(n+2)-C(n+2)k^{-1}\log(2+km)\}
      \ge c e^{-mn}.
$$
每片用 $C(k/s)^2$ 份 $A$ 的平移覆盖，中心各在原时间层。(6) 在两端分别使用，得
$$
         V_n\ge c(s/k)^4 e^{-mn}.
$$
联用 (8)，当 $n/r$ 大于只依赖固定输入及 $H$ 的常数时，$e^{-B(n/r-1)}$ 比所需下界还小，故 (2) 成立。余下有界区间用 $g$ 单调即可。

沿 $r\asymp R$ 的磁收敛列，轴点用[坐标夹逼与反射谱](../mass/limit.md#一个二阶矩与一个层谱检验)转成一份非负小窗与其共轭的正时间配对。在物理时间 $t$，(2) 给 $c e^{-\mu t}(1+t)^{-4}\log^{-4}(2+\mu t)$ 的下界，因横向有界处可用一范数下夹。反向用格点轴转移隙给至少 $\mu$ 的谱底，$\mu=0$ 时只需收缩性。故 $M=\mu$，无需在零质量处使用整层积分。

## 只在临界测量

取 (3) 和热单标条件。$R m_{\rm ax}(b_R)$ 已由[质量紧性](../mass/certificate.md#质量紧性读数与有限证书)一致有界。先在齐次 $b_R$ 图中，只把 $Q_{128r}\setminus Q_{\lfloor r/8\rfloor}$ 内两端皆在环中的边改至 $\beta_c$。此时 (4) 按临界压强使用，因两侧接回部分可保持 $b_R$，每个切口仍用临界柱上盖。保留同样的 $F,G$，仅视为有界角读数。

再把这组边改回 $b_R$。两端测试距改边及磁表均有固定比例间隙，故由[双真空配对的局部磁热界 (2)](wick.md#两种真空配对)，(4) 右侧只须另加
$$
             C_{H,L_0}(\beta_c-b_R) T_r
                        \le C'_{H,L_0}\delta^{3-d_0}.
$$
此误差先用在归一成模一的测试，特别对 $G$ 先除以 $M_{Q_{200r}}(y)$。常数对 $y$ 及远端星边一致。回到齐次后再作 (5)。先固定 $H$，后选足够小的 $\delta$，便有 (7)–(8) 所需的 $\eta$。这一步未比较两种温度下硬钉扎压强本身，也未假设三组外场的横向核逐边单调。
