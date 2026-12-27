# 两臂的第三枚标记和直连末图的普通桥

**研究推导，待复核。** 取[终点壳以后](reduce.md#结论)的三维零场最近邻单位球面、偶周期磁化率端点及该温度的周期热力学极限，固定有限 $N\ge3$。假定 W、$3/2<\rho<2$ 宽二荷纪录及小盒放大后的直连稀疏。这里把八次式的二次项分解到真实时间上。普通磁腿的方向需要在零锥之外也能选取。

## 相同磁终窗

三枚真标记 $i,j,k$ 的位置分属互离的内紧盒。$f$ 为另有正距的非负光滑内磁窗，写 $L=\int f,\ P_i=G_{x_i}(f)$，$G_{ij}=G(x_i-x_j)$。写
$$
       \mathbb E_*=\frac1m\int d\Pi_{(w,f),(w',f)},\qquad
             \tau^\ell_{i_1\to\cdots\to i_s}
                =b^{-s}T^\ell_{i_1\to\cdots\to i_s}.
$$
$\Pi$ 为两条指定的同表接入臂，$\ell=1,2$，$\ell'$ 表另一条。$\mathbb E_*$ 是未归一积分，质量趋于 $L^2$。时间由外端走向普通终端，按真实先后在各指定格点积分。另用[直连桥的一处标记](pinned.md#固定格点与小格)的概率 $\nu_i$，在走完这条桥的末图 $q$ 上读一条**新**普通桥 $\mu^q_{ff}$，只在该桥上记 $\tau_j=T_j/b$。

箭号 $\rightharpoonup^*$ 表三格点位置按 $r^{-3}$ 倍计数的乘积取弱星极限。以下各项在分离紧区上一致有界，沿原子列有
$$
 \boxed{\begin{aligned}
       \mathbb E_*\sum_\ell \tau_i^\ell
                             \tau_{j\to k}^{\ell'}
           &\rightharpoonup^* 2\alpha^3 P_i G_{jk} P_k,\\
       \int d\nu_i\int\tau_j\tau_k\,d\mu^q_{ff}
           &\rightharpoonup^* 2\alpha^2 P_j G_{jk} P_k .
 \end{aligned}}                                                     \tag{1}
$$
第一行保留有两枚标记的那一臂的次序。第二行按两种次序合计，因两终端相同，各占一半。$\alpha=1/2$。

写 $K_q(j,k)=\langle z_j^2\bar z_k^2\rangle_q$，以下 $q$ 改指走完两条接入臂以后的同表余图。对任意共同位置弱星聚点有
$$
 \boxed{\begin{aligned}
    \mathbb E_*\sum_\ell\tau^\ell_{i\to j\to k}
       &\rightharpoonup^* 2\alpha^3 L G_{ij}G_{jk} P_k+\delta,\\
    \mathbb E_*\sum_\ell\tau_i^\ell\, K_q(j,k)/b^2
       &\rightharpoonup^* 8\alpha^3 L G_{jk}^2 P_i-4\delta .
 \end{aligned}}                                                     \tag{2}
$$
$N\ge4$ 时 $\delta=0$。$N=3$ 时它在六种排列下相同，因而几乎处处
$$
 -2\alpha^3 L \min_{i,j,k}G_{ij}G_{jk}P_k
        \ \le\ \delta\ \le\
                     2\alpha^3 L \min_{i,j,k}G_{jk}^2 P_i .
                                                                    \tag{3}
$$
两处最小值都遍历排列。与[单弱端三访](../arrival/third.md#结论)相比，这里两臂共用末图，弱端单位保留实际双臂质量，未加长段纪录。三分量下的共同误差暂未消去。

## 普通终端可用任意实锥坐标

用[八次式 (1)](eight.md#记号和结论)的四根未来零方向 $D_0,\ldots,D_3$。磁源改为 $\mathrm i U_J$，$J$ 为各轴独立的光滑磁窗，另去掉磁高斯因子，
$$
   \mathcal P_r(J)=
       \frac{\langle U_{D_0}(w)U_{D_0}(w')
                 \prod_{a=1}^3 U_{D_a}(v_a)^2\,
                  e^{\mathrm i U_J+\langle U_J^2\rangle/2}\rangle}
                      {m(\alpha b)^3} .
$$
记 $X_0=\int[D_0,J]$，$X_a=G_{x_a}([D_a,J])$。仍记 $a_{ij}=2G_{ij}p_{ij},\ p_{ij}=[D_i,D_j],\ G_{0i}=1$，
$$
      T=\sum_{\{i,j\}}a_{ij}X_kX_l,\qquad
      S=\sum_{ij|kl}a_{ij}a_{kl},\qquad F=\prod X_i-T+S .
$$
对固定有限组源和角表，可在三位置占比趋一的集合上按系数读到
$$
     [\mathcal P_r]_2=-(2S+\lambda_r)T-h X_0^2+o(1),\qquad
                h=H(x_1,x_2,x_3)p_{12}p_{23}p_{31}/\alpha^3 .       \tag{4}
$$
下标指磁阶。$\lambda_r$ 是[同一零源下的四次修正](stereo.md#同一零源下的角度)，换角的齐次倍数照乘。它一致有界，且[弱星极限为零](reduce.md#结论)。

说明为何 (4) 允许非零范数的磁色。对任一好位置列，先取[第一色正单位](adapt.md#归一化全部子表) $N_S$，现在是八根固定腿，包含零至八阶。沿有正间隙的开锥，去磁指数的式子除以此单位后取极限，仍为非零实偶多项式，次数至多八。三种删一根真腿的表用它们自己的实际单位而无需换成 $N_S$，由[全部普通真点 (1)](many.md#分离的普通磁腿)给 $F\partial_i F$。两相邻表的商仍按插腿次序有非负虚部，因为各自只另乘正数。四个 $X$ 在光滑源上独立，甚至可用同一零方向的纯色窗达到。故[三份删腿商](quartet.md#结论)给全源上的 $C(F^2+\lambda F-h' X_0^2-c)$，$C>0$。限制到那一根零方向上，由[原八次式](eight.md#记号和结论)及其最高项知 $N_S/(m(\alpha b)^3)$ 有正上下界，撤去单位后 $C=1,\ h'=h$，$\lambda$ 是原来那份 $\lambda_r$ 的聚点。对有限个一般角表取共同好位置集合即可。其余角可用固定的多项式插值。

这里没有在全部格点三元组上假设 $\mathcal P_r$ 的均匀可积性。下文会先在好集合上作一项消元，消去后才在位置上取极限。

## 一条开路

在 (4) 置 $J=e f$，$e$ 为任意实 Lorentz 向量。记 $u_a=[D_a,e]$。两根普通腿接到不同固定腿时，固定部分有三条边。把两根弱腿合成图形上的同一个顶点 $0$，不在实图中改变它们的端点。每处二度，所以普通腿间是一条开路，其余顶点在圈内。三真点置换为 $i,j,k$。负的二次项按[真实切口](../tensor/cut.md#原格点恒等式)展开，有如下角式和系数。每个 $\mathcal W,\mathcal D$ 遍历六个排列，$\mathcal O,\mathcal K,\mathcal R$ 只选 $i$，$\mathcal H$ 只取一次。
$$
\begin{array}{c|c|l}
 &\text{角式}&\text{实际系数}\\ \hline
\mathcal W_{ijk}&p_{0i}p_{ij}p_{jk}u_0 u_k
       &(8/\alpha^3)\mathbb E_*\sum_\ell\tau_{i\to j\to k}^{\ell}\\
\mathcal D_{ijk}&p_{0i}p_{0j}p_{jk}u_i u_k
       &(8/\alpha^3)\mathbb E_*\sum_\ell\tau_i^\ell\tau_{j\to k}^{\ell'}\\
\mathcal O_i&p_{0i}^2p_{jk}u_j u_k
       &(2A_i/\alpha^3)\int d\nu_i\int\tau_j\tau_k\,d\mu^q_{ff}\\
\mathcal K_i&p_{0i}p_{jk}^2 u_0 u_i
       &(2/\alpha^3)\mathbb E_*\sum_\ell\tau_i^\ell K_q(j,k)/b^2\\
\mathcal H&p_{12}p_{23}p_{31}u_0^2
       &\mathbb E_* H_q(1,2,3)/(\alpha b)^3\\
\mathcal R_i&p_{0i}^2p_{jk}^2[e,e]
       &(A_i/(2\alpha^3))\int (K_q(j,k)/b^2)
                             (V_q(f,f)-V(f,f))\,d\nu_i .
\end{array}                                                         \tag{5}
$$
对 $\mathcal O,\mathcal R$，$q$ 是直连末图，$A_i$ 用[同一处的实际单位](pinned.md#固定格点与小格)，$V_q$ 为相应图的单轴磁协方差。$H_q$ 是两臂末图中三枚零方向的未定标二荷三点，三份内积均取一。$\mathcal R$ 是两根普通腿直接互接并扣掉高斯因子的项。

具体地，$\mathcal W,\mathcal D$ 中三个真位置的两根腿各有两种指派，外端到普通端的两种指派抵消 $2!$。$\mathcal K$ 中只有一枚开路标记，其余两枚已经包括在 $K_q$ 内。$\mathcal O$ 中弱端通过 $i$ 直接相连，余下的普通桥按两种次序合计。$j,k$ 的两枚标记给四种指派，除以两磁腿的 $2!$ 后留二。$\mathcal H$ 中弱端都是开路的外接腿，三真点自成一圈。

余下只有两种含弱端的长圈。若四点成圈，三枚标记都在直连桥上，允许另加普通桥或高斯常数。若三点成圈，直连桥有两枚标记，另一枚在普通桥上。两种在三位置的绝对积分都趋零。确实用 $L_0,L_1$ 表直连桥和普通桥在一共同大盒内的总定标占时，用 $d\Pi'$ 表两桥的共表测度。按[稀疏例外 (4)](pinned.md#转动第二枚标签)有 $m^{-1}\int L_0^2 d\Pi'\to0$，各正整数阶 $m^{-1}\int L_0^s d\Pi'$ 有界由[直连桥高矩 (2)](limb.md#结论)给出。又按首枚标记取样，由[新桥高矩 (1)](pinned.md#固定格点与小格)有 $m^{-1}\int L_0 L_1^2 d\Pi'=O(1)$。在 $m^{-1}L_0d\Pi'$ 下用 Cauchy 即可。

除 $\mathcal H$ 外，(5) 的各项在分离位置上一致有界。用[三枚标记交换 (3)](limb.md#双荷和内窗)，给两弱端同取正，三真点取两负一正。$\mathcal W$ 顺序取负正负，$\mathcal D$ 的两根臂分别取负及负正，$\mathcal O,\mathcal K,\mathcal R$ 都在 $i$ 取负、在 $j,k$ 取异号。两普通端也能染成异号，放开指定配对即得上界。这里 $A_i$ 本身有正上下界。

## 三个实色的消元

对上述二十二项，任取实系数，若对所有未来零方向 $D_a$ 和一切实 $e$ 的线性组合恒为零，则
$$
 \begin{gathered}
      \mathcal O,\mathcal D,\mathcal R\ \text{的系数全为零},\\
      \mathcal W\ \text{系数全为同一个数},\qquad
      \mathcal K\ \text{系数都为该数的相反数}.
 \end{gathered}                                                      \tag{6}
$$
若 $N\ge4$，则这些系数以及 $\mathcal H$ 的系数都为零。

取 $D_0=(1,1,0)$，其余方向用[立体投影](stereo.md#同一零源下的角度)的 $D(t_i)$，于是 $p_{0i}=1$。先让 $t_i$ 各只有一个实坐标，$p_{ij}=(t_i-t_j)^2/2$。取该横轴给 $e$，使 $u_i=t_i,\ u_0=0,\ [e,e]=-1$。组合中只剩 $\mathcal O,\mathcal D,\mathcal R$。对每个 $k$ 读 $t_k^4$，得到另外两份 $\mathcal R$ 系数之和为零，故三份皆零。读 $t_j^2 t_k^2$ 只剩 $\mathcal O_i$，读 $t_i t_k^3$ 随后只剩 $\mathcal D_{ijk}$。

余式除以 $u_0$，再取同一横轴。读 $t_j^4t_k$ 得 $\mathcal W_{ijk}$ 系数加 $\mathcal K_k$ 系数为零。记后一系数为 $c_k$，代回得
$$
   0=\sum_{k}c_k t_k p_{ij}(p_{ij}-p_{ik}-p_{jk})
       =-\sum_k c_k t_k p_{ij}(t_i-t_k)(t_j-t_k).
$$
除以三点的 Vandermonde 后为 $\sum_{\rm cyc} c_k t_k(t_i-t_j)=0$，所以三个 $c_k$ 相等。若至少有两个横轴，再用 $t_1=0,\ t_2=(1,0),\ t_3=(0,1)$ 和第一横轴的 $e$。此时上式第一和为 $-c_2/2$，故共同系数为零。$\mathcal H$ 单独不恒为零。这证明 (6)。

## 读出时间

在角多项式空间中先商去 $\mathcal H$ 的一维张成空间。等价地，可预选有限个一般角表和普通端方向，在这些表的取值空间中作相应的线性投影。有限选取是因为多项式空间有限维，一般角表上恒零等价于恒零。这样对 (4) 及 (5) 比较时，不需要每格控制三真点奇圈。在占比趋一的集合上消去该项以后，所有保留的系数一致有界或在绝对均值下趋零。因此坏集合可以舍去，并可用 $\lambda_r\rightharpoonup^*0$。其中 $T$ 中的空间系数在分离盒上连续，故允许相乘。

展开 $2ST$，五组 $\mathcal W,\mathcal D,\mathcal O,\mathcal K,\mathcal R$ 的系数依次为
$$
      16 L G_{ij}G_{jk}P_k,\quad 16 G_{jk} P_i P_k,\quad
      16 G_{jk}P_j P_k,\quad 16 L G_{jk}^2 P_i,\quad 0.
$$
应用 (6)，并用[整核饱和](../frame/saturation.md#只用宽纪录的必要条件)的 $A_i\to4\alpha$ 于局部绝对均值，恰得 (1)–(2)，再用时间及二荷非负即得 (3)。还得到 (5) 中 $\mathcal R_i$ 的实际系数弱星趋零，即保留直连末图中一对真二荷时，同图的未标记磁二点在这份平均中仍可换回原值。这里没有对 $\mathcal H$ 的实际系数另作一致可积结论。
