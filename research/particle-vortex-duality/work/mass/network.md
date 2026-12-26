# 任意整数荷表与周期的低温变分估计

**研究推导，待复核。** 本页直接在[原格作用](../gauge/source.md#参数和测试)上工作，不用重整化群输入。结论对所有偶边长、荷数、位置、合并和周期同时成立。代价是需要噪声相对格距足够小。[同时去格距与弱电荷](uniform.md#固定配平点)对点源谱底已无这个速度限制。

## 格点参数

正方三环面边长 $n\ge6$，$n$ 偶。令 $0<a\le1$，$\kappa>0$，$s\ge2$。在幺正规范中用非负标量 $w_x$、圆周键 $U_l=e^{i\theta_l}$（取主角）、整数面表 $m$ 及 $F=d\theta+2\pi m$。能量为
$$
       H_a=\tfrac12\sum_l |D_U w(l)|^2
          +\kappa a^2\sum_x(1-w_x^2)^2
          +\tfrac1{2a^2}\sum_p F_p^2,\qquad
            D_Uw(xy)=U_{xy}w_y-w_x .
$$
配分按 $e^{-sH_a}$ 对 $\prod_x d(w_x^2)\prod_l dU_l$ 积分、对 $m$ 求和。取原格距 $\epsilon$、质量平方增量 $t$、细格无量纲质量反项 $\delta m$，若
$$
     \lambda^2=1-\frac{t+\delta m/\epsilon^2}{4\kappa}>0,\qquad
       a=\lambda\epsilon,\qquad s=\lambda^2\epsilon/e^2,
$$
则原作用令 $\rho_x=\sqrt{s}\,w_x$ 即得到本模型，常数在配分比中消去。

选任意整数面表 $m^*$ 和任意周期同态 $P:\mathbb Z^3\to G$，$G$ 为交换群。允许的整数表为
$$
        \mathcal A=\{m:\ d(m-m^*)=0,\quad
                                   P K(m-m^*)=0\},
$$
$K$ 读闭表的三个截面周期。令 $\mathcal A_0$ 用同一 $P$ 将 $m^*$ 换成零。由此允许指定任意外单极表 $q=dm^*$，还可指定相对于一张引线表的全部或部分周期。取 $P=0$ 即完全放开周期。记
$$
       J_a(\mathcal A)=\inf_{m\in\mathcal A,w,U} H_a,\qquad
          z(\mathcal A)=Z(\mathcal A)/Z(\mathcal A_0).
$$

## 结论

常数只依赖 $\kappa$。令 $L_0=\log(2s/a)$。当 $s a^{14}\ge C L_0^4$ 时，有
$$
 \boxed{\quad
   \left(1-\frac{C L_0^4}{s a^{14}}\right)s J_a(\mathcal A)
      \ \le\ -\log z(\mathcal A)\
      \le \left(1+\frac{C L_0}{s a^2}\right)s J_a(\mathcal A).
       \quad}                                                      \tag{1}
$$
不要求配分比的分子来自小数目单极，也无总体积误差。$J_a=0$ 时正是同一扇区。幂次 $14$ 只来自下面采用的逐格接缝界。

## 一枚胞的能量

以 $V=n^3$，$Z_s$ 表 $dm=0$、无其它约束的配分。对 $u\ge1$ 有
$$
          (C^{-1} a^3 u^{-2})^V\le Z_u
                \le(C a^{-4} u^{-2})^V.                            \tag{2}
$$
下界限 $m=0$、$|w_x^2-1|\le(2\sqrt u)^{-1}$、
$|\theta_l|\le a/\sqrt u$ 即得。上界甚至可去掉 $dm=0$。对每根键用
$$
         |\theta_{xy}|\le C(|D_U w(xy)|+|w_x-1|+|w_y-1|).
$$
于是前两项能量控制 $c a^2(\sum (1-w_x^2)^2+\sum\theta_l^2)$。保留磁场项对每面整数求和，代价有界，再对每站一个实数与三根键积分得 (2)。

把每项能量等分给包含它的三胞，写 $\xi_B$ 为每胞所得。取任意一组胞 $D$ 和 $q$ 满足 $\operatorname{supp}q\subset D$。对 $0<\delta<1$，$\delta s\ge1$，
$$
      \frac1{Z_s}\sum_{dm=q}\int
          e^{-s H_a+(1-\delta)s\sum_{B\in D}\xi_B}
                         \le (C a^{-7}\delta^{-2})^{|D|}.          \tag{3}
$$
按[奇偶镜像棋盘](../bound/chess.md#带实面源的棋盘)，胞壁在原格站点上，字母为本胞荷及是否减轻本胞能量。壁面上的公共项按各自胞保留，反射时荷变号、能量不变。每种非空字母重复时得到全格 $\delta s$ 的配分，可以丢掉 $dm$ 约束来用 (2) 的上界。空白字母只给一。与 (2) 的下界合并即得。此处一次只使用有限个字母，(3) 与所选整数表无关。

## 与外荷或非零周期相连的整数面

以下取整数 $L\ge40$，后面选定。对所有 $m_p\ne0$ 的面，若它们的邻接三胞间最短距离至多 $4L$ 就连边，距离用周期最大范数。得若干分量。只保留下列分量的并集 $B_*$。

* 触及 $\operatorname{supp}q$ 中任一三胞的分量。
* 余下分量中自身闭合且至少一个实整数周期非零的分量。

两分量不会触及同一三胞，因此第一类以外均闭合。将其它分量的整数全改成零，所得 $m'$ 仍在 $\mathcal A$。记 $p_*=|B_*|$。若 $q\ne0$ 或 $\mathcal A\ne\mathcal A_0$，则 $p_*\ge1$。任何第二类分量至少有 $n$ 张面，因为要在每张平行截面读到同一非零周期。

给三胞标距离 $d$，即到触及 $B_*$ 的胞集的距离。令 $D=\{d\le L\}$，$Y=\sum_{B\in D}\xi_B$，则
$$
     |D|\le C L^3 p_*,\qquad Y\ge c a^2 p_* .
                                                                    \tag{4}
$$
对每张非零整数面，$|F_p|$ 与四周的 $|\theta_l|$ 之和至少为 $2\pi$，故用 (2) 所用逐键界即可。各项只被有限次重复。另有
$$
               J_a(\mathcal A)
                  \le (1+C a^{-4}e^{-c a^4L})\,Y .                 \tag{5}
$$
证明如下。在距离 $j+3$ 以内保留原 $w,U$，外侧全置一。站与键的距离取所有相邻三胞的距离最小值。整数一律取 $m'$，故在过渡层新旧整数都为零。对 $2\le j\le L-8$，变换后的总能量至多
$$
       \sum_{d<j}\xi_B+C_1 a^{-4}\sum_{j\le d<j+8}\xi_B .
$$
确实，不在交界处的项照抄或归零。交界处的势、键、面直接由邻近原 $(1-w_x^2)^2,\theta_l^2$ 之和乘 $C a^{-2}$ 支付，再用逐键界，所读的所有原能量分额都在该八层内。选择互不相交的这些八层，记从第 $j$ 层到 $L$ 的尾和为 $Y_j$。若某一步 $C_1 a^{-4}(Y_j-Y_{j+8})\le Y_j$，能量已不超过 $Y$。否则每步 $Y_{j+8}\le(1-c a^4)Y_j$。在最后一步直接用所剩的尾和，便得 (5)。在小环面上层可能为空，同一证明适用。

对给定 $p_*$，可能的 $B_*$ 至多
$$
                           (C L)^{C p_*}.                           \tag{6}
$$
第一类分量从其所触及外荷中最早的三胞及该胞的一张面出发，根的选择至多 $C^{p_*}$，因为 $|\operatorname{supp}q|\le2p_*$。第二类可各自任选一面为根，总代价至多 $(3n^3)^{p_*/n}\le C^{p_*}$。固定顺序后各分量大小的分拆代价也至多 $C^{p_*}$。在最大度数 $C L^3$ 的图上按树的往返回路枚举每个连通集即得。这里只记哪些面被选取，未记它们的整数值。

## 分子上界

取 $L=\lceil C_2 a^{-4}L_0\rceil$，使 (5) 的相对误差不超过 $1/s$。再取 $\delta=C_3 L_0^4/(s a^{14})\le1/4$，$C_3$ 足够大，参数门槛相应选取。在 (3) 中将左边限制到某一确定的 $B_*$，还原权重，(4)–(5) 给无倾斜权除以 $Z_s$ 后至多
$$
   e^{-(1-2\delta)s J_a(\mathcal A)/(1+1/s)}
       \exp\{-c\delta s a^2 p_*+C L^3 p_* \log(Ca^{-7}\delta^{-2})\}.
$$
因 $\log(Ca^{-7}\delta^{-2})\le C L_0$，负项可同时支付 (6) 并留下 $e^{-c'\delta s a^2 p_*}$。对 $p_*\ge1$ 求和，费用至多 $1/4$。若原事件仅为 $dm=0,K\ne0$，整个证明可取 $J_a=0$ 并从 $p_*\ge n$ 起求和。故所有零周期约束的分母至少为 $Z_s/2$。合并即得 (1) 的左边。这也给出原无荷的 $\Pr(K\ne0)\le C e^{-c s a^2 n}$，只须在最后一次求和用固定 $\delta=1/4$。

## 以正标量比例送入指定扇区

取分母 $\mathcal A_0$ 的期望。由 (2) 及其占比下界，用 $\mathbb E e^{s H_a/2}$ 和 Jensen 得
$$
                \mathbb E H_a/V\le C\log(2/a)/s .
$$
此律平移不变，且在 $U,m$ 同时共轭反号下不变。写
$$
   A=\mathbb E w_x^2,\qquad B=\mathbb E w_x^4,\qquad
       C_i=\mathbb E(w_x w_{x+e_i}\cos\theta_{x,x+e_i}).
$$
不必假定方向等价。单站换元 $w_x\mapsto \sqrt u\,w_x$ 对 $u=1$ 求导给
$$
       s\big[\sum_i(A-C_i)+2\kappa a^2(B-A)\big]=1.                 \tag{7}
$$
由 $A-C_i\ge0$、$B-2A+1\ge0$ 在能量中所占份额，得
$$
          |A-1|+|B-1|+\max_i|C_i-1|
                             \le C\log(2/a)/(s a^2).
$$

选任一试探 $(v,V_l,F^*)$，$m^*\!{}'$ 在 $\mathcal A$，$v$ 已投影到 $[0,1]$。先假设 $v_x>0$。在分母上作双射
$$
           w_x\mapsto v_x w_x,\qquad U_l\mapsto V_l U_l,\qquad
                              F\mapsto F+F^* .
$$
主支回绕的整数变化是整余边界，不改周期，故确实到达 $\mathcal A$。用 Jensen，上界 $-\log z(\mathcal A)$ 由平均作用改动减对数 Jacobian 给出。其值恰为
$$
 s\left[
    \tfrac12\sum_{l\parallel i} C_i |D_V v(l)|^2
     +\kappa a^2 B\sum_x(1-v_x^2)^2
     +\tfrac1{2a^2}\sum_p (F^*_p)^2
   \right]
         +\sum_x(v_x^2-1-\log v_x^2),                              \tag{8}
$$
第一项对全部方向都求和。事实上逐键差扣掉显示的梯度项后为 $(A-C_i)(v_x^2+v_y^2-2)/2$。势能余项为 $2\kappa a^2(B-A)(v_x^2-1)$，一起用 (7)。磁场交叉项由反号为零。这样，尺度变换的线性项不必按试探的支撑体积估计。

对一般试探，先换成 $\tilde v=(1-1/s)v+1/s$。势能不增，梯度按平方凸性至多多出 $\sum_l |V_l-1|^2/(2s)$，后者由逐键界至多 $C H_a(v,V,F^*)/(s a^2)$。又
$$
 \tilde v_x^2-1-\log\tilde v_x^2
                    \le C\log(2s)(1-\tilde v_x^2)^2 .
$$
所以 (8) 至多为 $(1+C L_0/(s a^2))s H_a(v,V,F^*)$，取下确界证 (1) 的右边。
