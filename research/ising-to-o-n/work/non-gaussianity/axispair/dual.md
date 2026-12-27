# 将第一刀改作真实终点后，末图上的全部有界方差探针

**研究推导，待复核。** 取[弱桥走完后的切口](../frame/fresh.md#真实时间的切口)的三维最近邻零场单位球面，$N=3,4$，偶周期磁化率端点的同温周期热力学极限，W、$3/2<\rho<2$ 宽二荷纪录、向外条件与有效尺度。用合格图 $q$、任意非负弱端 $W$ 及非负非零光滑磁窗 $f$，$V_q(W,f)=1$。记 $\nu=\mu^q_{W,f}$，$p$ 为末图，$x$ 为未缩放的真实终点，$K$ 是 $f$ 正集内的紧盒，$m=s^3 b_s$，$e=b_s/\sqrt{g_s}$。单点不带磁单位，$f_i=f(i/s)/(s^3\sqrt{g_s})$。在真实图上记
$$
   B_j^p(a,f)=\int T_j\,d\mu^p_{a,f}
          =\tfrac12\langle z_j^2\bar z_a\bar z_f\rangle_p .
$$
这里 $T_j$ 是原始时间，$z$ 含实际长度。以下 $V_p$ 一律是未冻结的真实二点。

## 末图任意有界方差窗

在全部弱桥资料给出后任取格点集 $D\subset sK$。则
$$
 \boxed{\quad
   \int \frac1m\sum_{j\in D}B_j^p(f,f)\,d\nu\to0
   \quad\Longrightarrow\quad
   \int S_D(p)^2\,d\nu\to0,\qquad
   S_D(p)=\sup_{a\ge0,\ V_p(a,a)\le1}\frac1m\sum_{j\in D} B_j^p(a,f).
       \quad}                                                       \tag{1}
$$
窗 $a$ 也可以在末图另选，无支撑要求。若只取 $D=sK$，不用前提，$S_D$ 的二次矩仍有上界。

### 随末图选场强

在 $p$ 上取 $\lambda=(1+V_p(f,f))^{-1/2}$。实色 $X,Y,Z$ 均乘 $\sqrt2$，加场 $\lambda Y(f)$，令 $P_p(\lambda)$ 为配分比。由同窗高斯上界，$1\le P_p(\lambda)\le\exp(1/2)$。给出 $(Y,Z)$ 平面及其补块的平方半径，$\mathbb E_{p,\lambda}$ 表半径平均，帽表示条件均值，置
$$
   H(i,j)=\widehat E Z_i Z_j,\qquad v_i=H(i,f),\qquad
   J(i,j)=\widehat E X_i X_j,\qquad r_i=m^{-1}\mathbf1_D(i)v_i.
$$
从 $a$ 到 $j$ 的段走补块，$j$ 到 $f$ 的段走带场平面。按[共表染色](../traceaxis/color.md#一份公共的底层测度)，所加的真实场只在余表读，余表配分比至少一。因此对每个非负 $a$，
$$
   \frac1m\sum_{j\in D}B_j^p(a,f)
         \le P_p(\lambda)\mathbb E_{p,\lambda}J(a,r),\qquad
     \mathbb E_{p,\lambda}J(a,a)\le V_p(a,a).
$$
后式把场轴与 $X$ 分在两块，以[两块格条件](../saturation/weak/passive.md#一份正实部不等式)撤场。故
$$
             S_D(p)^2\le \exp(1)\,\mathbb E_{p,\lambda} J(r,r).       \tag{2}
$$

用 $P_{ij}$ 表带场平面内 $i,j$ 分别接 $f$ 的指定共表质量。由[双角比较](../duplicate/angle.md#逐路差和双角上界)，
$$
            v_i v_j\le P_{ij}
                +\sqrt{2(1+V_p(f,f)) P_{ij} H(i,j)} .
$$
写 $[A]_d$ 表在 $\nu$ 下对 $\mathbb E_{p,\lambda} J(i,j)A_{ij}$ 求均值，并对 $i,j\in D$、$1\vee|i-j|_\infty\asymp ds$ 的二进档求和除以 $m^2$。有
$$
 \begin{aligned}
   [(1+V_p(f,f))P]_d&\lesssim_\epsilon d^{3-\rho-\epsilon},
      &\sum_d[(1+V_p(f,f))P]_d&\longrightarrow0,\\
   [H]_d&\lesssim_\epsilon d^{3-2\rho-\epsilon}.
 \end{aligned}                                                      \tag{3}
$$
确实 $J P$ 恰是另开一条桥的两枚有序时间，中段染 $X$。相对于零场的乘子为 $P_{p_*}(\lambda)/P_p(\lambda)\le P_{p_*}(1)$，$p_*$ 是两条桥都读完的图。这个上界与 $1+V_p(f,f)$ 在两桥测度下有任意固定阶矩，见[配分比矩](../frame/fresh.md#两份带场测度)。两枚限在 $D$ 的时间之积在零场一次均值趋零，由前提和时间高矩。小档的费用用最大胞时间和紧盒总时间，在 Hölder 中任取充分高的阶。$J H$ 平均是末图带场两根横色的二荷，在每张 $p$ 上单独用两块格条件去场，同[末图二荷 (3)](../frame/fresh.md#均值中的两张核)的旋转，取两色平方差在两处的乘积。之后用该页[零场两档](../frame/fresh.md#重合位置的费用)。这就得到 (3)，若不假设前提，中间的收敛换成有界。

逐档 Cauchy 的幂为 $3-3\rho/2-\epsilon>0$，所以固定档的收敛及尾档一致可和性给 (1)。使用依表选的小场仅为免去 (2) 外的无界配分比。

## 只含真实核的三次式

改令 $D$ 由弱桥的真实停法 $\sigma$ 选定，未停或已结束取空。设
$$
  Y=\frac1m\sum_{i\in D}T_i^{>\sigma},\qquad
  U_i=\frac{\mathbf1_{sK}(i)V_p(x,i)}{m e},\qquad
  Q=V_p(U,U)
     =\frac{\sum_{i,j\in sK}V_p(x,i)V_p(i,j)V_p(j,x)}{m^2 e^2}.
$$
则
$$
 \boxed{\quad
      \int Y^3\,d\nu\lesssim_K
        \int \mathbf1_{sK}(x)\sqrt Q\, S_D(p)\,d\nu .
     \quad}                                                         \tag{4}
$$
特别在 (1) 前提下，只要 $\int\mathbf1_{sK}(x)Q\,d\nu$ 有上界，就得到[一访绝对连续性](../frame/column.md#尚未消去的量)。式 (4) 中的 $Q$ 在初始选好 $q,W,f,K$ 后即确定为**整条桥和终点的函数**，与任何停法、选集和条件分块无关。

取 $\sigma$ 以后在 $D$ 的三枚有序时间，按第一刀 $x$ 截断。把第一刀直接读成 $W\to f$ 的真实终点，多付 $1/(m f_x)\lesssim_K1/e$。前缀在第一刀以前已触发原停法，所以在截短后的路径仍可重读 $\sigma$ 及 $D$。共用的真实停留按切口分开，第一刀正好等于停时的零测集略去。放开第一刀属于 $D$ 的要求，只保留 $x\in sK$。于是
$$
 \tfrac16\int Y^3\,d\nu
   \le\int\frac{\mathbf1_{sK}(x)}{m f_x}\,
     \frac1{m^2}\sum_{i,j\in D}
       \int B_j^{p-T^\chi}(i,f)\,d\mu^p_{x,i}(\chi)\,d\nu .
$$
现在 $p$ 恰是读到第一刀的图。对任意固定 $x,i,j,p$，用[平面荷表的非负亏损](../saturation/weak/passive.md#一份正实部不等式)的有限图部分，
$$
      \int B_j^{p-T^\chi}(i,f)\,d\mu^p_{x,i}(\chi)
                     \le V_p(x,i) B_j^p(i,f).                      \tag{5}
$$
在 $B_j^p$ 的指定配法中两根负腿只能各自接到 $j$，故可在整张角表使用同号单调性。把 $i$ 放开至 $sK$，按 $U$ 合并即得 (4)。

上述推导把问题移到末图三次式。$Q$ 的两枚内部位置即使有宏观间隙，也没有[一条桥上两枚分离时间](chord.md#旧路后的一根弱桥)的抽样权。尤其 $U$ 未由一张固定的磁窗支配，上述有界性仍是附加条件。
