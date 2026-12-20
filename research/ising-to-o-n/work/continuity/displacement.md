# 有序 XY 的全部弱场位移矩

考虑三维最近邻 XY 的固定有序温度，取齐次正场 $0<h\le1$ 自由穷竭态，沿用[二阶矩估计](scalar-variance/mass.md)的 $K_h(x),M(h),m>0,\rho$ 及 $|x|=|x|_\infty$。以下证明
$$
 \boxed{\quad
     h^2\sum_{|x|\ge R}|x|^2 K_h(x)
       \le C\exp\!\big[-c\log^2(2+\sqrt h R)\big]
                 \quad(R\ge1).
       \quad}                                                         \tag{1}
$$
常数只依赖固定温度。因而在位移概率 $hK_h(x)/M(h)$ 下，$\sqrt h\,x$ 的全部固定阶矩收敛至 Fourier 变换为 $1/(1+(\rho/m)|p|^2)$ 的概率律的相应矩。这里的 Fourier 约定是 $\mathbb E e^{\mathrm i p\cdot x}$。结论不含全局指数矩或质量下界。

要点是对预测的二阶矩本身使用[带终点标签的单次输运](scalar-variance/transport.md)。右端用同一尺度稍小处的两个量，一个是位移尾，另一个是预测方差。二者可以同时迭代。

## 两个量

对实数 $R\ge1$ 定义
$$
 \begin{aligned}
     T_h(R)&=h^2\sum_{|x|\ge R}|x|^2K_h(x),\\
     F_R&=h\sum_{x\in Q_{R/8}} Y_x,\qquad
          \mathcal F_S=\sigma(s_x:x\in S),\\
     W_R(S)&=\|\mathbb E[F_R\mid\mathcal F_S]\|_2^2,\qquad
     V_h(R)=R^{-1}W_R(\{|x|\ge 2R/3\}),\\
     B(s)&=\sup_{0<h\le1,\ R\ge1,\ \sqrt h R\ge s}
                               \max(T_h(R),V_h(R)).
 \end{aligned}
$$
这里 $Q_a$ 表示格点闭立方体。由二阶矩界和[真实自旋截面的容量界 (5)](predict-ward.md#二真自旋截面上的旋转)，$B(0)\le C$。取固定大整数 $D$，例如 $256$。以下取充分大整数 $R$，令 $s=\sqrt h R$，只考虑 $s\ge 2D$。记 $B_-=B(s/D)$。

在任何 $S\subset\{|x|\ge R/4\}$ 上有
$$
                   W_R(S)\le C R B_- .                              \tag{2}
$$
事实上，把 $Q_{R/8}$ 用有界个平移的 $Q_{R/64}$ 覆盖，每个中心 $y$ 在 $Q_{R/8}$ 内。$S$ 在每个中心外至少 $R/8$，大于 $(2/3)(R/8)$。每个小立方体的完整磁源按平移不变性和投影收缩给出二阶矩上界 $(R/8)V_h(R/8)$。重叠的重复计数只增大预测方差，因为同一观察集下各点预测的交矩非负，见[同号预测 (1)](predict-ward.md#一任意共同的观测集)。只须对整个 $\{|x|\ge R/4\}$ 作此比较，其补集有限，故可从自由盒用同一个条件 Gibbs 核送极限。再用三角不等式即得 (2)。

## 同一个截面配两个源

用[二阶矩估计第三节](scalar-variance/mass.md#三多尺度随机截面)的随机截面 $S$，它满足
$$
       \{|x|\ge2R/3\}\subset S\subset\{|x|\ge R/4\}.
$$
写 $H_S=\mathbb E(F_R\mid\mathcal F_S)$，$\Gamma(S)$ 为内边界。分别令
$$
                G=F_R,\qquad
                G=h\sum_{3R/4\le|x|\le3R} Y_x.
$$
第一种选择给 $\mathbb E(H_S G)=W_R(S)\ge R V_h(R)$，第二种选择给 $\mathbb E(H_S G)=\mathbb E(F_R G)$。在每种选择下，$G$ 的支撑与 $\Gamma(S)$ 都相隔至少 $R/12-2$。因而该页 (6) 的条件符号协方差余项均为 $O(R^{12}e^{-cR^{1/4}})$。这一步对第一种选择只比较 $H_S$ 与 $G$，无需将 $G$ 视为 $\mathcal F_S$ 可测。

给出对该页 (9)–(10) 的两个带参数读法，所有常数独立于 $s,R,h$。令 $L$ 为不超过 $R^{1/8}$ 的最大二次幂，$\Delta_{2l}(i,S)=W_R(S\cup Q_{2l}(i))-W_R(S\setminus Q_{2l}(i))$，并令
$$
        J_l(S)=\sum_{i:\operatorname{dist}(i,\Gamma(S))\le2l}
                                    \sqrt{\Delta_{2l}(i,S)} .
$$
对充分大 $R$，有
$$
 \begin{aligned}
  |\mathbb E(H_S G)| &\le
    C\sum_{l=1,2,4,\ldots,L}
      \min\!\big(s^{-1}\sqrt{B_-},e^{-c l^{1/4}}\big)\,J_l(S)
                    +C e^{-c R^{1/32}},\\
  \mathbb E_{\rm cut}J_l(S)&\le C l^C R
                             \big(\sqrt{B_-}+e^{-c R^{1/4}}\big).
 \end{aligned}                                                       \tag{3}
$$

第一式仍用同一个角度输运速度 $w_i$，按所选的 $G$ 取终点标签。在距截面 $2L$ 内，由该页 (7) 有
$$
     \mathbb E w_i^2\le C h\sum_{j\in\operatorname{supp}G}K_h(i-j)
              \le \frac{C}{hR^2}T_h(R/40)\le C s^{-2}B_- .
$$
该页 (9) 的证明中，直接角导数和第一项短距离差用这个上界。其它差保留
$\min(C s^{-2} B_-,Ce^{-cl^{1/4}})$，取平方根，不再用几何平均。超过 $2L$ 的尾与末项只损失 $R$ 的固定次幂，乘 $e^{-cL^{1/4}}$ 后可用上式余项吸收。

第二式在该页 (12) 后对整层参数一起平移。在起伏截断事件上，把区间起点的预测方差 $CR$ 换成 (2) 的 $CR B_-$。例外概率仍至多 $CR^3e^{-R^{1/4}}$，其上的预测方差取粗界 $CR^6$。这只变动 Cauchy 的方差一项，故累乘因子是 $\sqrt{B_-}+e^{-c R^{1/4}}$，正如 (3)。

## 闭合递推

把 (3) 合并，按 $l\le \log^8(2+s)$ 与其补集分开。前者用第一项，后者用拉伸指数，得到
$$
   V_h(R)+h^2\sum_{R\le |x|\le 2R}|x|^2 K_h(x)
    \le C\,\frac{\log^C(2+s)}s\,B(s/D)+C e^{-c\log^2(2+s)} .         \tag{4}
$$
其中环带用的是第二种 $G$，任一所列位移都被至少 $cR^3$ 对点读到。$s\le R$，故 (3) 的余项皆可吸收。将 (4) 在 $R,2R,4R,\ldots$ 上求和，$B$ 单调不增，两个系数的和都仍有相同的上界，常数可改。实半径的尾由向上取整处理，预测项可直接按实半径构造截面，阈值与支撑仍用原实数。取上确界即得，对充分大 $s$，
$$
       B(s)\le s^{-1/2}B(s/D)+C e^{-c\log^2 s}.
$$
取 $0<\eta<\min(c,1/(8\log D))$，乘 $e^{\eta\log^2 s}$，右侧首项成为至多 $s^{-1/4}$ 乘上尺度 $s/D$ 的同一加权量。迭代至固定有界区间即证 (1)。

由 (1) 和 $M(h)\ge m$，对每个固定 $p>0$，按二进环带求和可得 $\sqrt h\,|x|$ 的 $p$ 阶矩一致可积。由[正场预解算子](../lee/resolvent.md#定理)与[二阶矩亏损的消失](scalar-variance/mass.md)，取 $R=1/\sqrt h$，推动后的位移概率弱收敛到文首的概率律。故全部混合矩也收敛。特别地，对第一个坐标和整数 $k\ge1$，
$$
     \lim_{h\downarrow0}\frac{h^{k+1}}{M(h)}
                     \sum_x x_1^{2k}K_h(x)
           =(2k)!\,(\rho/m)^k .
$$
