# 共形候选在整盒白噪声律上的定量割线

**条件定理，待复核。** 固定三维 $\beta_\chi$ 自由 XY 的一份非高斯共形候选 $P$。在[完整两图](curtain.md)中考虑趋近它的其它非高斯共形候选 $Q$，以同一磁窗方差为一。取 $1<2\Delta_S<3/2$，有标准柱曲率上界。假定所用单场常数一致，包括[一胞升阶](migration.md#一枚局部量的升阶)用到的有限带准备和矩。两项主要输入是[单场报告预测 (1) 和交叠原函数 (3)](join.md)，允许确定全部参数后对 $Q$ 充分近时成立。它们尚未由格点证明。

## 结论

在 $[-m,m]^3$ 读完整报告 $\Phi_S+Z$，$p_m,q_m$ 分别为相对标准白噪声的密度，取
$$
       D=\sup_{m\in\mathbb N,\ m\ge1}m^{-a} H(p_m,q_m)
$$
如[完整表距离](curtain.md#距离)。设 $Q\ne P$，$D$ 足够小。存在固定有限张余弦表 $F_i$，单位 $F_0$ 为定标平方窗，使
$$
        x=(\mathbb E_Q F_i-\mathbb E_P F_i)_{i\ge1},\qquad
                       |x|\asymp D .                              \tag{1}
$$
并有一枚由 $x$ 线性确定的实不变维数三初级态 $A=A(x)$，$\|A\|\le C D$，及固定 $\nu>0,B<\infty$，使
$$
   \boxed{\quad
       \left\|\sqrt{q_m}-\sqrt{p_m}
                    -\tfrac12\sqrt{p_m}\,v_{A,m}\right\|_2
                     \le C m^B D^{1+\nu}\qquad(m\ge1).
         \quad}                                                    \tag{2}
$$

$v_{A,m}$ 是[二阶密度 (3)](dual.md#固定响应的密度)给出的
$$
             \mathcal V_A=I_A-\tfrac12 I_A(F_0)N
$$
在 $p_m$ 下的代表。对每个固定支撑区域和固定 $L^2$ 上界的实磁窗 $f_i$，任意固定 $j$，还有
$$
       \left|(\mathbb E_Q-\mathbb E_P-\mathcal V_A)
                              \prod_{i=1}^j\Phi(f_i)\right|
                    \le C_j D^{1+\nu}\prod_i\|f_i\|_2 .             \tag{3}
$$
磁矩响应按同一张表的去噪多项式读取。这里没有固定磁窗总数来定义 $D$。

## 空间平均

令 $D=\epsilon^K$，$N_{\rm sph}=\epsilon^{-2}$，$L=\epsilon^{-1}$。采用[移到基场 (3)](migration.md#截取和转移)的局部势 $V_v$。取[有限表插值](continuity.md#与已经选定的有限表一致)的远端截止 $b\ge20$，写 $R_F=F-\sum_i a_i(F)F_i$。以下用 $m\le\epsilon^{-1/20}$ 的粗表反号偶测试 $F=f(W)$，$|f|\le1$，$\omega=\|f\|_{2,p_m+q_m}$，$\Omega=\omega+D^{1.01}$。也可用固定支撑的去噪复指数，取 $\Omega=1$。插值系数至多 $C m^{B_0}\omega$，$B_0$ 在 $a$ 前固定。$F_0$ 和各 $F_i$ 在报告上始终用固定的去噪式读取。

对 $F$ 及每枚固定测试用同一份 $V_v$，在第一图的平坦区按剖分周期相位与空间正交群作平均。

中心每一周期中的势可取同一规则，先令其在基场中心化。半径 $s=C h\epsilon$ 可含其物理支撑。按[精确解码](migration.md#精确解码)，在这枚球中，一份局部势 $H_{s,x}$ 所读的精细表噪声与粗噪声相关算子正是
$$
                 \epsilon^{\alpha_P} U_{s,x}\mathcal I ,
$$
其中 $\mathcal I$ 是在归一球内的空间等距嵌入，允许取子集及正交转向。这是[共同噪声 (1)](shared.md#实验)中的 $D_{s,x}$，其中固定形状算子范数至多一。每个周期的形状数有界，$\|H\|_2\le C D\epsilon^{-2\zeta}$。

先补成平面整格。$s$ 倍的形状尺度和网格周期相差固定倍数。相位平均给 $(h\epsilon)^{-3}\int dx$，对每个形状分别作积分。先平均私有噪声，转动的平均可移入插入测试，得到[真场二阶响应 (1)](dual.md)；共同噪声的剩余按[完整白噪声 (2)](shared.md#实验)处理，其主项因 $N(R_F)=0$ 消去。于是中心贡献至多
$$
                C m^{B_1}\Omega D\epsilon^{-2\zeta} s^\eta .
$$
外区与补出的整格均在 $B_{cL}$ 外，且无共同噪声。从测试侧的 $[0,b]$ 清零及[远区 (3)](../exit/far.md#远区的估计)，其合计不超过
$$
       C m^{B_2}\Omega D\epsilon^{-2\zeta}
                          \left(\epsilon^{-6} L^{-b}
                                      +\epsilon^{-3}L^{3-b}\right).
$$
实际外区只用球面胞数上界。整格补项按距离负 $b$ 次幂求和。

取 $\zeta<\eta/100$，$\kappa$ 充分小，合并[两场合并 (3)](migration.md#截取和转移)，有
$$
           |(\mathbb E_{Q^t}-\mathbb E_P)R_F|
                   \le C m^{B_3}\Omega D\epsilon^{\eta/3},
         \qquad t=(\Delta_Q-\Delta_P)\log\epsilon .                \tag{4}
$$
$Q^t$ 表报告信号额外乘 $e^t$。对固定复指数窗，误差上界统一只需支撑和 $L^2$ 界，因为所有固定阶磁矩由局部可积的二点核控制。去噪指数的响应按完整白噪声读数延拓，取实部与虚部及反号平均即可。

## 恢复共同单位

由[两场振幅导数差 (5)](amplitude.md#两场的导数差)，$H(p_m,q_m)\le m^a D$，再用固定表系数及 $N_P(R_F)=0$，有
$$
                     |N_Q(R_F)|\le C m^{B_4+a/2} D^{1/2}\Omega .
$$
固定表若超出 $m$ 盒，可先在自身的固定盒用 $H\le C_a D$。由[振幅二阶余量 (4)](amplitude.md#传给完整表)，
$$
  |(\mathbb E_{Q^t}-\mathbb E_Q-t N_Q)R_F|
                       \le C m^{B_5} t^2(\Omega+|t|).
$$
对固定去噪指数，由[振幅密度 (1)](amplitude.md#密度沿振幅曲线)及其实际二阶矩同样成立。写 $\delta_Q=\mathbb E_Q-\mathbb E_P$，取小的固定 $\rho>0$，由 $|t|\lesssim D|\log D|$ 得
$$
      \boxed{\quad
           |\delta_Q R_F|\le C m^{B_*+a/2}D\epsilon^\rho \Omega .
              \quad}                                              \tag{5}
$$

$B_*$ 与 $a$ 无关。参数顺序为先定谱隙、$b,\eta,\zeta$，再取 $K$ 充分大以支付[势的误差](join.md#四重交叠的条件)和[合并误差](migration.md#截取和转移)。再取 $a> 40K+4(B_*+1)$，必要时增大 $B_*$ 覆盖其它固定表、固定响应的盒半径幂。最后取 $\kappa$ 足够小。$K$ 不需按固定表的总方向数选择。

## 由固定表识别

取 $\omega_m=H(p_m,q_m)\ge m^a D/2$ 的一盒，故 $m\le\epsilon^{-1/20}$。取 $f=(q_m-p_m)/(q_m+p_m)$，它自动反号偶，且 $\omega_m\le\omega\le\sqrt2\,\omega_m$，$\delta_Q F=\omega^2$。由 (5) 及 $F_0$ 的定标，
$$
             \omega^2\le C m^{B_*+a/2}\omega
                                     (|x|+D\epsilon^\rho).
$$
由 $a>B_*+a/2$ 可吸收，得 $D\le C|x|$。反向由固定表匹配下的二阶去噪读数及 Hellinger 直接得到 (1)。

取一次固定负向伸缩的表 $D_{-u}F_i$，$u>0$，应用 (5)。因两场均为伸缩不动场，按[一次归一化的矩阵 (5)](../exit/table.md#推导有限维步)得
$$
                        (I-M_u)x=O(D\epsilon^\rho+D^2).
$$
归一化振幅交叉项只用固定表的导数差 $O(D^{1/2})$ 时亦足够，将 $D^2$ 换成 $D^{3/2}$ 即可。对偶矩阵 $M_u$ 的特征值一处半单，特征空间为 $\mathcal V_A$ 在固定表的像。

将 $x$ 投到这空间，按固定线性右逆选取 $A=A(x)$，有 $\|A\|\le C D$。其它分量为 $O(D\epsilon^\rho)$，可略减 $\rho$。于是 (5) 给出
$$
        |(\delta_Q-\mathcal V_A)F|
                  \le C m^{B_*+a/2} D^{1+\nu_0}
                                       (\omega+D^{1.01}),
                   \qquad \nu_0=\rho/K .                          \tag{6}
$$
固定复磁窗的去噪指数用 $\Omega=1$。对多个方向的复振幅取 Cauchy 导数即得 (3)，最后按多线性恢复各腿的范数。所有这些窗可先按 $L^2$ 缩到单位球，再乘回范数。

## 平方根的二阶范数

由[固定响应的密度 (3)](dual.md#固定响应的密度)，$v=v_{A,m}$ 满足
$$
                         \|v\|_{2+\delta,p_m}\le C m^{B_0}D .
$$
写 $r=(q_m-p_m-p_m v)/(p_m+q_m)$，$w=\|r\|_{2,p_m+q_m}$。在 $|r|>2$ 处有 $|r|\le 2p_m|v|/(p_m+q_m)$，故
$$
          \int_{|r|>2}|r|^2(p_m+q_m)\le C (m^{B_0}D)^{2+\delta}.
$$
对 $m\le\epsilon^{-1/20}$ 以 $f=\frac12r\mathbf1_{\{|r|\le2\}}$ 用 (6)。$v$ 可取反号偶代表，且测试阶数为二时 $\omega\le w$。得
$$
              w^2\le C m^{B_*+a/2} D^{1+\nu_0}(w+D^{1.01})
                               +C(m^{B_0}D)^{2+\delta}.
$$
所以对某个固定 $\nu>0$ 有 $w\le C m^{B_6}D^{1+\nu}$。

最后有逐点恒等式
$$
 \sqrt{q_m}-\sqrt{p_m}-\tfrac12\sqrt{p_m} v
     =r\,\frac{p_m+q_m}{\sqrt{p_m}+\sqrt{q_m}}
      +\frac{\sqrt{p_m}-\sqrt{q_m}}{\sqrt{p_m}+\sqrt{q_m}}\,
                                                 \tfrac12\sqrt{p_m}v .
$$
第一项二阶至多 $w$。第二项的比值模至多一，在 $p_m$ 下二阶至多 $m^a D$，用 $v$ 的较高矩即得固定幂增益。略减 $\nu$ 便得 (2)。对 $m>\epsilon^{-1/20}$，由恒定的大界 $\sqrt2+C m^{B_0}D$，取 $B>B_0+40K$ 直接成立。

在[维三三点数与响应同核](countable.md)的附加前提下，(1)、(3) 给出该文所需的共同幂次割线。完整白噪声的 (2) 另保留了测试的二阶几何。以上尚未取得原格点所需的两项报告条件、等式场存在性或维三核条件。
