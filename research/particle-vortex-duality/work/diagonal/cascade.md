# 原站项沿高度的跨背景比较

**研究推导，待复核。** 固定[阻尼比较](damping.md#输入和密度)中的常数与窗口。以下比较各自可容许的两份真实输入，不要求在两份输入上有共同的小角表、整数周期或共同的连续变动路径。只在各份内部对标签作开关。

## 原中心与递推

按高度 $h\le i\le N$ 记 $r_i=\mathrm{rh}(i)$，$K'\ell_i\le r_i\le 2K'\ell_i$，允许 $r_h=r_{h+1}$。把源码的初层移到 $h$。令
$$
 R_i=\mathrm{RR}(\sigma,i),\qquad H_i=\mathrm{HO}(\sigma,i-1)
                      \quad(i>h),\qquad
 A_i(x;Y_i)=(\mathrm{mS}+\mathrm{WS})_i(x;Y_i,w).
$$
$H_i$ 按**所在细层**编号。$\pi_{k i}$ 是从 $k$ 投到 $i$ 的父块映射。固定 $Y_i$ 后，以上各层每次选当前移心 $s=\mathrm{shf}$，即 $\eta=0$，所得构形写为 $Y_k^*$。记
$$
             T_{i;k,x}(Y_i)=A_k(x;Y_k^*),\qquad
             k>i,\quad x\in H_k\setminus R_k .
$$
由 [stepF](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRegF.lean#L126-L139)，这恰是高度 $i$ 函数的 $\mathrm{tS}$，其步号为 $k-1$。由 [IndC0](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L205-L220)，
$$
 -\log\mathcal G_i(Y_i)
      =-\log\mathrm{Cst}_i+\sum_{x\notin R_i} A_i(x;Y_i)
                  +\sum_{k>i}\sum_{x\in H_k\setminus R_k} T_{i;k,x}(Y_i).
                                                                    \tag{1}
$$
$\mathrm{Cst}_i$ 只读参数与几何。对父站 $o\notin R_{i-1}$，用[阻尼密度 (1)](damping.md#输入和密度)，有精确递推
$$
 \begin{aligned}
 A_{i-1}(o;Y_{i-1})
     &=\sum_{\pi_{i,i-1}x=o}\big(A_i(x;Y_i^*)+D_i(x)\big)\\
     &\quad+\mathrm{kerX}(Y_{i-1},Y_i^*,o)-\mathrm{vS}_{i-1}(o)
                              +M_{i-1}(o;Y_{i-1}),\\
 M_j(o;Y_j)&=-\sum_{z\notin R_j} kR_j(o,z)\,\mathrm{gx}_j(z)
           +\left(mR_j-\sum_{z\in R_j} kR_j(z,o)\right)\mathrm{gx}_j(o).
 \end{aligned}                                                       \tag{2}
$$
[重排系数和](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperIndF.lean#L46-L48)控制 $|mR_j|$ 与 $kR_j$ 的行指数和为 $C25^{N-j}$，列和减小速率后亦然。而
$\mathrm{gx}_j(z)=25^{j-N}(g_j^2|Z_j(z)|^2-a_j^2)$，
见[原定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRegF.lean#L44-L53)。由[全窗参考界](history.md#全部窗口内的小参考场)，在 $j<N,\ z\notin R_j$ 的求和范围，后一括号有界。这使 $M_j$ 的值及背景变化尾都不损失 $N$ 的因子。

## 比较的几何

取同一结构 $\sigma$、保留数据 $w$ 和[可动域](../current/patch.md#冻结的标量与可变的键)。两份初值 $Y_h,Y'_h$ 在 $E_h$ 外相同，$E_h$ 可为全部可动位置的任意子集，键按起点计。两份初值分别满足[活动塔的起始条件](../gauge/tower.md#初始条件和记号)。允许的良域余地取足，即 $E_h$ 距 $R_h$ 至少 $C_0r_h$。比较一路向细处生成的两份构形，各步可选择同一任意未移心标签，也可都用各自的 $\eta=0$ 位置。以下差分记为 $\Delta$。

取 $E_i$ 为 $E_{i-1}$ 的全体子站的 $C r_i$ 邻域，$C$ 是固定的大常数。由[有限传播](../gauge/tower.md#有限传播)，各步差异只在 $E_i$ 内。这里移心也一致。事实上[移心公式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRegF.lean#L82-L107)对一个分量可能涉及整个矩阵的逆，但它的全部输入只读该分量的保留集和固定倍 $r_i$ 的邻域。由[铺分距离](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPavF.lean#L46-L59)，$H_i,R_i$ 向 $h$ 投影均落在 $R_h$，且
$$
 d_k(x,E_k)\ \ge\
             5^{k-i}\big(d_i(\pi_{k i}x,E_i)-C_* r_i\big)
                           \qquad(k>i).                             \tag{3}
$$
这是按 $i$ 层单位对 $C\sum_{j>i}5^{i-j}(r_j+1)$ 求和。先定 $C,C_*$，再把 $C_0$ 取得足够大，就使所有读取移心的父场都相同。全程只用固定物理盒中 $a_h r_h=o(d)$ 的余地。

## 两种差分

令 $\beta_i$ 如[阻尼比较 (4)](damping.md#两份背景)。对上述全部配对路径，有
$$
 \boxed{\qquad
     |\Delta A_i(x)|\le e^{8\ell_i}
                              e^{-\beta_i d_i(x,E_i)},\quad x\notin R_i .
             \qquad}                                              \tag{4}
$$
先说明各自背景内的另一种差分。给定 $Y_{i-1}$，把当前层 $Y_i=Y_i(l)$ 作为未移心标签的函数。对 $z$ 的单站振幅，存在固定 $c>0$ 使
$$
 \begin{aligned}
 \operatorname{osc}_z A_i(x;Y_i(l))
      &\le C e^{3\ell_i}e^{-c d_i(x,z)},\\
 \operatorname{osc}_z T_{i;k,x}(Y_i(l))
      &\le C e^{-c5^{k-i}r_i}e^{-c d_i(\pi_{k i}x,z)}
                                  \qquad(k>i).
 \end{aligned}                                                     \tag{5}
$$
这些式子不以 (4) 为前提。给出所用系统估计的具体读法。

* 第一个读数取 [sw_bd](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperVertProof.lean#L1284-L1315)，函数分别为 $\mathrm{mS}$ 与 $\mathrm{WS}$。取平凡父系统、无分量开关，利用[逐站规范不变](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperVertProof.lean#L1128-L1140)及 [IndC1](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L221-L228)。$i<N$ 时 $x\notin R_i$ 的 $r_i$ 球不遇深区，满足该式的几何条件。$i=N$ 时若此条件不满足，则 $x$ 距离所有活动标签超过固定邻格数。由[铺分距离 (a)](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPavF.lean#L48-L54)和[最细作用](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRegF.lean#L60-L71)，这个读数对当前标签恒定。此例无须对深部裸作用给出绝对界。
* 第二个读数直接取 [termT](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperVertProof.lean#L2138-L2145)，它保留了 [IndC3](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L230-L236) 在细站上的高度因子。这里用源码中的步号 $i-1,k-1$。以上两式对当前非空站集 $U$ 的原点混合差分，分别给出前因子 $K'+e^{3\ell_i}$ 和 $2K'e^{-(3/2)\gamma5^{k-i}r_i}$，乘上
  $$
             C|U|\,(C_{K'}g_iP_i)^{|U|}
                       e^{-(7/10)\gamma\,\mathrm{net}(p,U)},
  $$
  其中 $p=x$ 或 $\pi_{k i}x$。这是把标签总振幅除以 $P_i$ 后用 $5|U|$ 界住，并用 $\mathrm{cl0}^{-1}=C g_i$。可容许性与小量正是[全窗单步误差](history.md#高度增大时的单步误差)中的条件。在一个背景内 $s$ 固定，$\eta=l-s$，对全窗展开原点混合差分，只保留含 $z$ 的集合，按[网络计数](release.md#真实高层标签满足块比较)求和即得 (5)。

## 从细到粗

在 $i<N$，由 IndC1 和铺分距离 (b)，$|A_i(x)|\le K'+e^{3\ell_i}$。因此对任何预先指定的固定 $L$，若 $d_i(x,E_i)\le Lr_i$，则 (4) 由绝对界成立，只需在 $K',L$ 选定后令 $h$ 足够大，因 $\beta_i K'\to0$。最细层用相同论证及有限作用距离。其深部例外因远离 $E_N$，两份最细输入在那里相同。

假设 (4) 已在 $i,\ldots,N$ 成立。对同一父背景下的当前步，除常数和虚设高斯外，阻尼前的 $V$ 是
$$
 \sum_{x\notin R_i} A_i(x;Y_i(l))
     +\sum_{k>i}\sum_{x\in H_k\setminus R_k} T_{i;k,x}(Y_i(l))
     +\sum_{o\notin R_{i-1}}\mathrm{kerX}(Y_{i-1},Y_i(l),o).         \tag{6}
$$
这由 (1) 及一步核的正积分表示给出。对前两组逐项估计 $\operatorname{osc}_z\Delta$。一方面由两份 (5) 相加，另一方面由两次 (4) 相加，后者在 $T$ 项上沿中心塔用第 $k$ 层的 (4)。取前者的 $1/10$ 次幂乘后者的 $9/10$ 次幂。

对第一组，取 $h$ 足够大使 $0.9\beta_i<c/20$，按 $x$ 求和即给 $Ce^{8\ell_i}e^{-0.9\beta_i d_i(z,E_i)}$。第二组按 $p=\pi_{k i}x$ 合并。由 (3) 和 $\beta_k\ge0.95^{k-i}\beta_i$，
$$
 \beta_k d_k(x,E_k)\ge
                 \beta_i d_i(p,E_i)-C_* \beta_i r_i .
$$
损失的 $e^{0.9 C_*\beta_i r_i}$ 用 (5) 的高度因子一半付清。余下一半可对 $125^{k-i}$ 个子站及 $e^{8(\ell_k-\ell_i)}$ 求和，再对 $p$ 用同一卷积界，得到相同上界。末组的核在父子场中只读固定邻格。对不在 $E_i$ 固定邻域的 $z$，其单站差为零，近者用截于一的振幅即可。因此[阻尼比较 (5)](damping.md#两份背景)成立，取 $E=E_i$。

回到 (2)。若 $r=d_{i-1}(o,E_{i-1})>L r_{i-1}$，$L$ 固定充分大，则各子站到 $E_i$ 的距离至少 $4r$，核相同，重排项差至多 $Ce^{-c r}$。子站的 $A_i$ 用 (4)，$D_i$ 用[阻尼比较 (6)](damping.md#两份背景)。最慢的空间指数仍为
$$
                    4\cdot 0.30\cdot0.95\,\beta_{i-1} r
                                 =1.14\beta_{i-1}r .
$$
因 $\beta_{i-1}r_{i-1}\to\infty$，这点余量足以支付 $125$ 个子站、固定系数以及 $\ell_i$ 的固定次幂。$e^{8\ell_i}/e^{8\ell_{i-1}}=5^4$ 也是固定数。增大 $h$ 后得到父层 (4)。近者已经由绝对界处理，归纳完成。

## 保留项的求和

若 $x\in H_k\setminus R_k$，则 $p=\pi_{kh}x\in R_h$。由 (3)、(4) 及 $d_h(p,E_h)\ge C_0r_h$，有
$$
     |\Delta T_{h;k,x}|
          \le C_h e^{-c_h4^{k-h}}e^{-c_h d_h(p,E_h)} .              \tag{7}
$$
这里 $4<5\cdot0.95$，故可先消化 $e^{8\ell_k}$。下标 $h$ 表示允许依赖已选常数及停止高度，与 $N$、体积和背景无关。按每个 $p$ 汇合时 $125^{k-h}$ 的个数可和。固定同一外围中一份准许的参考 $Y_h^\circ$，它可在放宽余地后从可数稠密表中选，**不随所比较的周期变化**。于是在 (1) 中把所有 $T$ 的参考值并入外围常数，余下逐站中心取
$$
 Q_p(Y_h)=
 \begin{cases}
      A_h(p;Y_h), &p\notin R_h,\\
      \displaystyle\sum_{\substack{k>h,\ x\in H_k\setminus R_k\\
                                     \pi_{kh}x=p}}
         \big(T_{h;k,x}(Y_h)-T_{h;k,x}(Y_h^\circ)\big), &p\in R_h .
 \end{cases}                                                       \tag{8}
$$
它们的绝对值至多 $C_h$，两份背景的差至多 $C_h e^{-c_h d_h(p,E_h)}$。由 [RegLaw](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperIndF.lean#L20-L39)，站规范若在冻结站和保留祖先处为一，则每一项不变。这里没有对每个 $T$ 本身强加深度一致的绝对和界。[中心的导数](station.md)另由真实正积分估计。
