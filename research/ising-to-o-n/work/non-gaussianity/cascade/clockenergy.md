# 任取多档的累计交量几乎有平方可和的临界能量

**研究推导，待复核。** 对[两套开边一起运动](../reconnect/motion.md)的累计交量，加强[临界能量消失](../plateau/energy.md)。将时间分成相邻两半，在每个空间小胞按两个时段的占用分配一个权。沿占用所取的点，这些权在空间缩尺时构成有界鞅。下面把它的振荡与取点后磁平方在一批尺度上的总偏差配在一起。

## 结论

三维最近邻、周期磁化率端点 $\beta_*$、W、可积二荷牛顿纪录，任意固定有限 $N\ge3$。取运动时间 $[0,T]$、速度 $\Gamma_t$ 及 $M_I=\int_I\Gamma_t\,dt$，均同[两色运动 (1)](../reconnect/motion.md#正量的交换)。取非负光滑对称紧支核 $\eta$，积分一，在原点的邻域有正底。令 $l_j=2^{-j}$，$\eta_l=l^{-3}\eta(\cdot/l)$。对紧盒 $K$ 和 $M=M_{[0,T]}$ 置
$$
                e_j=l_j\,\mathbb E\int_K(\eta_{l_j}*M)^2 dx .
$$
则对任意 $n$ 个不同的正整数形成的集合 $D$，
$$
      \boxed{\qquad
          \sum_{j\in D} e_j\lesssim_{K,T,f,g,\eta}
                         \sqrt n\,\log^2(2+n).
             \qquad}                                               \tag{1}
$$
所以 $e_j$ 本身趋零，递减重排的第 $n$ 项至多 $C n^{-1/2}\log^2(2+n)$，特别 $\sum_j e_j^{2+\epsilon}<\infty$ 对每个 $\epsilon>0$ 成立。对任一子时段也可用正性。这里还没有得到一次可和。

## 取点的两个界

写 $U_t=\alpha P_X(t)$，$U_t-U_s=M_{[s,t]}$，$P_X$ 是第一实轴牛顿场的 Wick 平方的一半。取
$$
     V_j=l_j\,\eta_{l_j}*\eta_{l_j},\qquad
     C_*=\alpha\int |y|^{-1}(\eta*\eta)(y)\,dy,\qquad
     Z_j(t,x)=(V_j*U_t)(x)-C_* .
$$
在任意固定大紧盒 $K'$，任意时间区间 $I\subset[0,T]$ 和任意 $m$ 个不同档组成的集合 $E$，有
$$
 \begin{aligned}
     \mathbb E\int_I\!\int_{K'}\left|\sum_{j\in E}Z_j(t,x)\right|^2
                                \Gamma_t(dx)\,dt &\lesssim |I|m,\\
     \mathbb E\int_I\!\int_{K'}
         \sup_{|z-x|\le 4 l_j}
                 l_j |\nabla(V_j*U_t)(z)|\,\Gamma_t(dx)\,dt
                               &\lesssim |I|.
 \end{aligned}                                                     \tag{2}
$$
先说明其来源。原律以 $\Gamma_0$ 取点，在 $(x,U_0)$ 上得到
$$
           \alpha p_f(x)p_g(x)\,dx\
           \operatorname{Law}\big(\alpha P+L_{xf}\big).
$$
这里 $p_f=G*f$，$P$ 是单轴零场磁平方的一半并按 Wick 定心，$L_{xf}$ 是独立参考布朗桥的占用。确实第一轴平方可由给定开边时的平滑条件平方恢复，见[同色分离 (1)](../reconnect/sign.md#两轴的独立符号)。取点乘子中的块符号平均可以撤掉，留下 $X(f)Y(g)$ 乘异色标签。再按[两臂取点 (1)](../thickness/shift.md#两种正测度)的磁收缩计算，第二轴只给 $p_g$，第一轴就是[单色端点平移](../positive/tiny.md#在全图块取点以后看一个平方)。只在固定有限组平滑读数上调用这个计算即可。传到运动中的任意时段，右端先对测试取平方，再积分开根，费用乘 $C |I|$。这由[运动密度](../reconnect/rotation.md#密度及能量)、$\Gamma_0(K')$ 的固定高矩和 Cauchy 得到，亦即[沿流取点 (5)](../skew/flow.md#沿流的取点律)的同一论证。在先取得联合极限后作此估计，可先限于有界连续柱测试，再用单调类和截断。固定尺度的空间导数上确界可在可数稠密中心取。

为证 (2) 首行，在原取点律下控制四次矩。$P$ 的部分由 Wick 缩并给出，$V_i,V_j$ 对 $G^2$ 的内积为 $O(2^{-|i-j|})$，故二阶矩 $O(m)$，四阶矩 $O(m^2)$。后一项也可将高斯二次型对角化直接展开。对桥的部分，置
$$
      v=\sum_{j\in E}V_j(\cdot-x),\qquad u=\alpha G*v .
$$
于是 $u(x)=m C_*$，每一项势的梯度由 $C l_j/(l_j+|y-x|)^2$ 上控。几何级数给
$$
        |\nabla u(y)|^2
             \lesssim\sum_{j\in E}\frac{l_j^2}{(l_j+|y-x|)^4},
       \qquad \sup_z\alpha G*(|\nabla u|^2)(z)\lesssim m .
$$
确实按半径相对于 $|y-x|$ 的大小分为两组，每组平方和不小于和的平方乘固定常数。第二式每项放缩到单位半径即得。

用生成元 $\Delta/(4\pi\alpha)$ 的自由布朗运动，从 $x$ 出发，按终点 $f(B_s)\,ds/(\alpha p_f(x))$ 积分时长。由 Itô 公式，
$$
        \int_0^s v(B_a)\,da-m C_*=-u(B_s)+\mathcal N_s ,
$$
其中鞅的二次变差为常数乘 $\int_0^s|\nabla u(B_a)|^2 da$。按时间排序再用上式的势上界，该积分到无穷的第 $q$ 阶矩至多 $q!(C m)^q$。故鞅极大值的八阶矩为 $O(m^4)$。终点权 $\int_0^\infty f(B_s)ds$ 的二阶矩有界，故 Cauchy 后鞅部分的带权四阶矩为 $O(m^2)$。又 $u(y)\lesssim1+\log_+(1/|x-y|)$，终点密度为 $G(x-y) f(y)/p_f(x)$，故另一项的带权四阶矩一致有界。$p_f$ 在 $K'$ 有正下界，遂证第一行。第二行的 $P$ 部分按牛顿缩放化为固定光滑度下的局部导数上确界，用光滑核及固定阶矩即可。桥的部分用 $l_j|\nabla V_j(z-y)|\lesssim l_j^{-2}\mathbf1_{|x-y|\le C l_j}$，这一正窗的布朗势有统一上界，同样按时间排序即可。

还用到对每个固定 $C>0$ 和 $p=1,2$，
$$
       \mathbb E\int_{K'}
          \big[l_j^{-2}M_I(B(x,C l_j))\big]^p M_I(dx)
                                 \lesssim |I|^{p+1}.                \tag{3}
$$
取支在稍大盒、原点附近有正底的卷积核。把空间分成边长 $l_j$ 的小盒，同一盒内左端由稍大盒的质量的 $p+1$ 次幂乘 $l_j^{-2p}$ 上控。再把稍大盒质量放进卷积，用[速度的空间矩 (4)](../reconnect/motion.md#速度的空间矩)及时间 Jensen 即得 (3)。

## 时间分成两半

固定非负光滑紧支 $\phi$，在 $K$ 的一个足够大邻域上等于一。记
$$
          \mu(dt,dx)=\phi(x)\Gamma_t(dx)\,dt,\quad
          \mu_I=\phi M_I .
$$
固定 $I=[a,b]$，按中点分成先后两段 $J,H$。用独立均匀平移的嵌套二进格，平移在单位立方体内选定，层 $k\ge0$ 的胞边长 $2^{-k}$，$Q_k(x)$ 为含 $x$ 的半开胞。置
$$
        p_k(x)=\mu_J(Q_k(x))/\mu_I(Q_k(x)),
$$
零分母取零。在 $\mu_I$ 下这是 $d\mu_J/d\mu_I$ 关于逐层分割的有界鞅，即使给定整份运动和格网也成立。以下平均也包含独立平移。

取正整数 $h$，只看 $j>h$。先有
$$
 \left|\mathbb E\sum_{j\in D,\ j>h}
       \int_{I\times\mathbb R^3}
       [p_{j+h}(x)-\mathbf1_J(t)]\,\phi(x) Z_j(t,x)\,d\mu\right|
                     \lesssim |I|\sqrt n\,\log(2+n).                \tag{4}
$$
对 $\mathbf1_J$ 直接用 (2)。说明鞅权的部分。将所列层递增排序并补零至二的幂，按编号作二进分块。在每个块 $D'$ 用其首项的 $p$，再向两个子块各自的首项修正。每层修正中，右子块前多出两个首项间的 $p$ 差，左子块不变。所用首项差对应两两不交的鞅增量区段，故这些差的平方和对 $\mu_I$ 积分后至多是 $\mu_I(\mathbb R^3)$。其期望为 $O(|I|)$。右子块内的 $Z$ 和按 (2) 作平方积分再求和，至多为 $C |I| n$。按概率、时空和子块一起用 Cauchy，每层付 $C|I|\sqrt n$，最粗的首项本身同样，故得 (4)。没有要求鞅权对取点的噪声适应。

## 把时间序项换成交量

对每个 $j$，在 (4) 的积分内写 $U_t=U_a+M_{[a,t]}$，先看不含增量的部分。因 $p_{j+h}$ 在细胞上恰是 $\mathbf1_J$ 的时间平均，
$$
      \int[p_{j+h}(x)-\mathbf1_J(t)]
                      \phi(x)[(V_j*U_a)(x)-C_*]\,d\mu
$$
在把第二行因子换成每个细胞上的常数后为零。保留原因子的误差期望至多 $C 2^{-h}|I|$。确实用细胞直径乘局部导数上确界，写 $U_a=U_t-M_{[a,t]}$，第一部分由 (2) 及单档二阶界给出，后一部分的带尺度导数由 $C l_j^{-2} M_I(B(x,C l_j))$ 控制，使用 (3)。这里取 $K'$ 充分大以包住所用盒子。

余下的有序二点积分中，把 $\phi(x)^2$ 换成 $\phi(x)\phi(y)$，每档费用至多 $C l_j |I|^2$，用 (3) 及核的支撑即可。用 $p=p_{j+h}$ 略写，所得积分为
$$
       \iint_{s<t} [p(x)-\mathbf1_J(t)] V_j(x-y)
                              \,\mu(dt,dx)\mu(ds,dy).
$$
时间只在 $I$ 取，时间边缘无原子。因 $J$ 是前半段，含 $\mathbf1_J$ 的部分正好给 $-\tfrac12\langle\mu_J,V_j*\mu_J\rangle$。另一部分可用无序积分的一半代替，误差绝对值不超过
$$
               \iint |p(x)-p(y)| V_j(x-y)\,\mu_I(dx)\mu_I(dy).
                                                                    \tag{5}
$$
无序积分中将 $p\mu_I$ 换成 $\mu_J$，误差期望至多 $C 2^{-h}|I|^2$，用细胞上的常数抵消和 (3)，这次只需求 $V_j*\mu_I$ 的局部导数。于是主项恰为
$$
                       \tfrac12\langle\mu_J,V_j*\mu_H\rangle .
$$

在 (5) 将 $p$ 和 $p_{j-h}$ 比较。较粗的两个胞若不同，费用的平均至多 $C 2^{-h}|I|^2$，因为核支撑内两点落入不同粗胞的平移概率至多 $C2^{-h}$，且各权均在 $[0,1]$。两个尺度之间的差 $d_j=p_{j+h}-p_{j-h}$ 则满足
$$
  \begin{aligned}
      \sum_{j\in D,\ j>h}\int d_j^2\,d\mu_I
                          &\le 2h\,\mu_I(\mathbb R^3),\\
      \mathbb E\sum_{j\in D,\ j>h}
             \int |d_j(x)|(V_j*\mu_I)(x)\,\mu_I(dx)
                          &\lesssim |I|^2\sqrt{n h}.
  \end{aligned}
$$
首行因每个鞅差只重复至多 $2h$ 次，次行用 (3) 和 Cauchy。这就控制了 (5)。

取 $h=\lceil 2\log_2(2+n)\rceil$，去掉的 $j\le h$ 各用 (3)。对任一时间二分得到
$$
      \sum_{j\in D}\mathbb E\langle\mu_J,V_j*\mu_H\rangle
                           \lesssim |I|\sqrt n\,\log(2+n).           \tag{6}
$$

## 时间递推

将整个时间段平分至 $2^d$ 段，取 $n\le 2^d<2n$。每层的左右交量用 (6)，全部层只付 $C T\sqrt n\,\log^2(2+n)$。最末层同段的 $n$ 档总费用由 (3) 给 $O(nT^2 2^{-d})$。不同时间对在恰一层首次分开，故以上合计控制所有
$$
       \sum_{j\in D}\mathbb E\langle\mu_{[0,T]},V_j*\mu_{[0,T]}\rangle .
$$
因 $\mu_{[0,T]}=\phi M$，核非负且 $\phi$ 在 $K$ 邻域为一，这就给 (1)。

估计并不排除 $e_j$ 只按 $1/j$ 下降。若用逐层祖先跟踪来要求时间较早的某个磁块一直保有比例，尚需进一步约束交点处的分裂次数，或降低每一层所需的费用。
