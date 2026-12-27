# 经过中层的磁根响应

**研究推导，待复核。** 在[外层增量](nest.md)的三维零场最近邻单位球面、固定有限 $N\ge3$、偶周期磁化率端点原温度的周期极限 $\pi$ 下假设 W。取三个尺度
$$
                            r\ll s\ll t .
$$
$s,t$ 是 $3/2<\rho<2$ 的宽二荷纪录。中层 $s$ 先取[磁链](../tensor/apply.md#结论)的共同子列，极限磁核记为 $\mathcal G$。用原始单位 $z_i=s_i^1+\mathrm i s_i^2$，$G(i,j)=\pi z_i\bar z_j$，$g_s=G(0,s e_1)$，$B$ 取[两窗的记号](aperture.md#结论)。非负主窗 $b$，终端非负窗 $w$，$G(b,w)>0$ 时，定义概率表
$$
 \begin{gathered}
   D_b=B(b,b;b,b),\qquad \Delta_b=D_b/G(b,b)^2,\\
   \frac{\pi_{2u\Re z_b}[\Re z_w]}{uG(b,w)}
                 =\int_{[0,1]}\frac{d\nu_{w|b}(\alpha)}
                                {1+u^2\sqrt{D_b}\,\alpha}.
 \end{gathered}
$$
这是[单腿的留数表](nest.md#每枚根的版本)，**主窗的倒根已除以自身平方和开根**。窗乘正常数不改变此表。用 $b_r$ 表支在 $Q_{Cr}$ 的任意非负非零小窗，本页只在此记号中用 $b_r$ 指窗。$w_s,w_t$ 是相应尺度上固定非负非零有界密度壳窗的格胞权。

## 结论

下列两式中，两份概率表之差对每个连续测试趋零。
$$
 \boxed{\begin{aligned}
    D_{b_r}^{1/2}/(g_s\|b_r\|_1^2)\to\infty
       &\quad\Longrightarrow\quad
               \nu_{w_t|b_r}-\nu_{w_s|b_r}\longrightarrow0,\\
    \sqrt{\Delta_{w_t}}\,g_s/g_t\to\infty,\quad
       \mathcal G\ \text{有向外正则半径}
       &\quad\Longrightarrow\quad
               \nu_{b_r|w_t}-\nu_{w_s|w_t}\longrightarrow0 .
 \end{aligned}}                                                     \tag{1}
$$
向外正则指[正则半径 (1)](../blocktilt/horizon.md#结论)。第一行不要求中层的向外正则。内端可以是任一真格点。第一行在 $r$ 也为宽纪录且 $b_r$ 为普通固定概率窗时，条件就是 $\sqrt{\Delta_{b_r}}\,g_r/g_s\to\infty$。两式都不需知道两层之间的二荷比。特别地，第一矩和所有极点单位实场的磁化比也可以分别比较；若要求时间参数统一，可在 $u^2\sqrt{D_b}$ 的任意固定紧区间上取上确界。

## 中层单位和一条实段

以下改取 $S_i=z_i/\sqrt{g_s}$，$K=G/g_s$，所有四点差在 $S$ 单位计。记 $h$ 为主窗，$w$ 为读出方向，均非负，选定正比例因子使
$$
        K(h,w)=1,\qquad
        \Lambda=B_S(h,h;h,h)^{1/4}\longrightarrow\infty .
$$
第一行的主窗归一为 $h=b_r/\|b_r\|_1$。第二行取 $h$ 为 $w_t$ 乘正数使 $K(h,0)=1$。后一场的质量 $\asymp g_s/g_t$，$K(h,h)\asymp g_s/g_t$，用[普通增长](../twoplane/regular.md#结论)和固定壳窗的方差比较即可。故上述发散性就是 (1) 相应前提。

考虑中尺度穿孔空间中的任意固定紧盒有限并，只在其上报告。写
$$
        A_i=K(h,i),\quad b_i'=K(w,i),\quad
        U_i=(-\mathrm i S_i,-\mathrm i\bar S_i)/\sqrt n,\qquad n=s^3 .
$$
两行均一致有界。第一行应用时，$A_i$ 在所取区域上一致趋近 $\mathcal G(i/s)$，第二行应用时趋近一。读出窗是更远的 $w_t$ 或更近的 $b_r$ 时，$b_i'$ 分别趋近一、$\mathcal G(i/s)$。普通中层窗的行则趋于该窗与 $\mathcal G$ 的卷积再作相应归一。这些结论由普通磁核在分离紧集上的一致收敛及近对 $d^{-\rho}$ 的行和得出。两窗的归一中若一窗在 $t$，还用了在 $o(t)$ 位移下外壳点值的相对变化为 $o(1)$。

取任意固定 $a>0$，令
$$
   Y=-\mathrm i(a S_h+a^{-1}\bar S_h),\quad X=-\mathrm i\bar S_w,\qquad
   \pi_z=\frac{e^{zY/\Lambda}\pi}{\pi e^{zY/\Lambda}},\qquad
   L_w(z)=\int\frac{d\nu_{w|h}(\alpha)}{1-z^2\alpha}.
$$
这里 $z$ 作实参数。主窗配分的各个根在 $|z|\ge1$，因为正倒根除以平方和开根后至多为一。总荷配平给
$$
     \pi_z X=-\frac{az}{\Lambda}\,L_w(z),\qquad
     \pi_z U_i=-\frac{z}{\Lambda\sqrt n}
                       (a^{-1},a)\,A_i L_i(z),                      \tag{2}
$$
其中 $L_i$ 用第 $i$ 个点作终端。$A_i=0$ 时将相应乘积置零。取小固定 $c>0$，在 $[-c,c]$ 有 $1\le L_i\le(1-c^2)^{-1}$，一阶导数有统一界，$L_w$ 也一样。对 (2) 求导即给[实段传递 (1)](pass.md#设定)中涉及 $Y$ 的两个协方差界。

## 磁矩阵的初始界

在零参数，$U$ 的逐阶 Wick 收敛用[固定阶磁张量](../fock/cumulant.md#结论)。带 $X$ 时，若 $w$ 为普通中层窗，在普通表多取一枚磁腿缩并即可，报告区可和该窗相交。若 $w$ 为小窗或远窗，用[一行的强回归 (1)](../duplicate/cloud.md#结论)的 $p=1$ 式。说明为何常数行在此不需向外正则。所引证明的正则半径只用于得到[纯反号核 (2)–(3)](../duplicate/cloud.md#消去二阶核中的零势方向)。用于一根外腿时，零腿和一腿的纯反号式由定义精确成立。该文[添入普通腿](../duplicate/cloud.md#添入任意普通腿)只用到 $j=0,1$ 这两个纯反号式，近对处理也只用实际的一次行及普通核。因此 $p=1$ 时可从该节直接开始。

下面补 $|z|\le c$ 的其余协方差界。记 $J_i$ 为 $-\mathrm i S_i,-\mathrm i\bar S_i$ 中任一，暂不带 $n^{-1/2}$，另可取 $J_*=X$。写 $K_{ij}=K(i,j)$，$K_{*j}=K(w,j)$。当 $j$ 是报告区格点，$i$ 是格点或 $*$ 时，
$$
  |\kappa(Y,Y,J_i,J_j)|
          \lesssim_a 1+\Lambda\sqrt{K_{ij}} .                       \tag{3}
$$
确实在两荷中展开，$B_S(h,h;i,j)\lesssim1$ 由同号非负及配对上界。另有
$$
    |B_S(h,i;h,j)|^2
         \le B_S(h,h;h,j)\,B_S(i,i;h,j)
         \lesssim \Lambda^2 K_{ij}.
$$
这里第一对用半正定性，首因子至多 $\Lambda^2 K(h,j)$，由[三比一交错](../traceaxis/exchange.md#正交亏损的符号)。第二因子至多 $K(i,h)K(i,j)$。若另一种排列不同，交换 $i,j$ 即可，两种论证都只用 $K(i,h),K(j,h)$ 有界。

在[锥场下的两份实平方 (2)](../forecast/factor.md#高阶变分)中，用 $Y$ 作沿线方向、$J_i,J_j$ 作两枚标号。其 $l_i=O_a(1)$、$q_i=O_a(\Lambda^2)$，故 $D_{ij}\lesssim\sqrt{K_{ij}}$，$P_{ij}\lesssim_a\Lambda$。沿线四阶累积量为 $-12\Lambda^4$，因为两种荷各出现两次，$a$ 抵消。因此 $c$ 可选为与 $a$ 无关的绝对小常数。在 $z/\Lambda$ 处由 (3) 及零参数奇次消失，
$$
   |\operatorname{Cov}_{\pi_z}(J_i,J_j)-\pi[J_iJ_j]|
              \lesssim_a \Lambda^{-2}+\Lambda^{-1}\sqrt{K_{ij}} .
$$
恢复 $U$ 的计数单位后，$U,U$ 的差在 Hilbert–Schmidt 范数有界，$X,U$ 的差在二范数有界，只需 $n^{-2}\sum_{ij}K_{ij}=O(1)$ 和 $K_{*j}=O(1)$。这验证了[实段传递](pass.md#设定)的全部初值。不要求 $K(w,w)$ 有界。

## 一份报告中的两条响应

在该固定报告区取非负有界分片连续的 $c^+,c^-$，构造真实的[两荷逐点报告](../blocktilt/survival.md#结论)
$$
       (BU)_i=(c_i^+ U_i^+-c_i^- U_i^-)/\sqrt2,\qquad
           \Gamma=I+\frac{c^+ K c^-+c^- K c^+}{2n}.
$$
这里 $U_i^\pm$ 按前面写出的次序。系数在使用处同时为正且比值有正上下界，否则同时为零，故[实锥稳定性](../blocktilt/boost.md#实锥)适用。要求 $\Gamma$ 有统一正底。

由 (2) 及 $\pi[U_i X]=-(b_i',0)/\sqrt n$，[实段传递 (2)](pass.md#结论)中的 $R(z)/a$ 为
$$
          L_w(z)-\frac1{2n}
            \langle c^+ b',\Gamma^{-1}
                              (c^--a^{-2}c^+) A L(z)\rangle .
$$
$A L(z)$ 表逐点 $A_i L_i(z)$。在 $z=0$ 时均用 $L=1$。先固定报告和 $a$ 送格距，再送 $a\to\infty$；含 $a^{-2}$ 一项在每份报告中可按有界算子和行范数去掉。记
$$
              E_w(z)=L_w(z)-\frac1{2n}
                \langle c^+ b',\Gamma^{-1} c^- A L(z)\rangle .
$$
则对任何所用的固定报告及 $0<|z|\le c/2$，
$$
      \liminf E_w(z)\ge0,\qquad
      \limsup [E_w(z)-4E_w(0)]\le0 .                               \tag{4}
$$
两份读出窗改变的只是左行 $c^+ b'$ 和直接项 $L_w$。中间的每一份点响应均用同一个主窗 $h$，无需对它们预先取连续极限。

## 相隔很远的球

分别用下列两套参考行，在中层连续坐标中写成 $(A_*,b_*)$，
$$
       (\mathcal G(x),1)\quad\text{或}\quad (1,\mathcal G(x)).
$$
第一套用于 (1) 首行，第二套用于末行。取 $l$ 个互离小球，$\chi$ 为各球均匀概率测度密度之和，$\gamma=l^{-3/4}$。用
$$
               c^-=\sqrt{\gamma\chi}/A_* ,\qquad
               c^+=\sqrt{\gamma\chi}/b_* .
$$
在连续极限令 $H=\sqrt{\gamma\chi}$。则
$$
   \Gamma=I+H\otimes H/2+E,\qquad
   \|E\|_{\rm op}=o_l(1),\qquad
   \tfrac12\langle H,\Gamma^{-1}H\rangle\longrightarrow1 .          \tag{5}
$$
第一套球向零靠近，用[内扇面的互离球](../frame/fan.md#相隔很远的尺度)，常数行取一。第二套球向外放远，用[向外的互离球](../blocktilt/horizon.md#向外取许多互离的球)，此处才需向外正则。两套计算均见[常数行及核行](../duplicate/cloud.md#消去二阶核中的零势方向)。具体地，在每球上 $\mathcal G(x)$ 与球距对应的核值可比，同球的核
$\mathcal G(x-y)(1/\mathcal G(x)+1/\mathcal G(y))/2$ 按该球概率密度积分的行和有统一界。不同球让它一致接近 $1/2$，误差小于 $l^{-2}$。故 $\|E\|_{\rm op}\lesssim\gamma(1+l^{-1})$，且 $\|H\|_2^2=l\gamma\to\infty$。秩一反演即给 (5)。对每个固定 $l$ 先取格距极限，所述算子界由近对行和及分离核一致收敛传入，内积按格胞嵌入取值。

用 $w$ 为 $w_t$ 或 $b_r$ 的那份读出时，$b'\to b_*$；用 $w_s$ 时在所选各球上都有
$$
                     |b'/b_*-1|\le l^{-2}+o_{\rm grid}(1).
$$
对第一套，这是固定壳窗的势在原点连续且归一后为一。对第二套，用外正则半径的球，$\mathcal G(|x|/2)\lesssim\mathcal G(|x|)$，对 Yukawa 混合微分得 $\nabla\log\mathcal G=O(1/|x|)$，故任意固定中窗在这些球上的势均可用总质量乘 $\mathcal G(x)$。该窗与 $h$ 的归一使总质量趋于一。两套球在选取时均能把初始半径取得所需地小或大。

因此两份 $E_w(0)$ 在先格距、再 $l\to\infty$ 后均为零。对 $E_w(z)$，两份内积之差至多为 $C l^{-2}\|H\|_2^2+o_{\rm grid}(1)$，由 $\Gamma$ 正底及 $L_i(z)$ 有界即可。由 (4)，两份直接项 $L_w(z)$ 之差必趋零。在任一共同弱极限上取 $z=0$ 附近的 Taylor 展开，读出全部矩，紧区间多项式逼近给出 (1)。
