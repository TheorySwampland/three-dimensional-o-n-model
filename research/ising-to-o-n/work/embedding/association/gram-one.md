# 秩一协方差的两个复高斯探针

对[两个探针的判据](two-probe.md)，若 $C$ 逐项非负且秩一，则任意复场 $h_i$ 都满足该文的 (2)–(4)。本页对场没有共线限制。还可在 $S$ 的各个坐标加相互独立的额外高斯噪声，见末节。

## 约化与内部体积

先设 $C_{ij}=t_i t_j$，所有 $t_i>0$。单个标准圆复高斯 $z$ 有密度 $e^{-|z|^2}d^2z/\pi$。取 $\xi_i=t_i z$。把 $h_i$ 换成 $h_i/t_i$，两个探针的平移变量同样除以各自的 $t_a,t_b$，则[混合导数界 (2)](two-probe.md#三种写法)左右同乘 $t_a t_b\prod_{i\in S} t_i^2$。因此只需 $t_i=1$ 的情形。零系数可从严格正逼近，混合导数界在配分函数严格正的位置传到极限。

取
$$
 p(z)=\prod_{i\in S}(z+h_i),\qquad
 G(z,q)=\begin{pmatrix}q&z\\\bar z&1\end{pmatrix},\qquad
 L_i(z,q)=q+2\operatorname{Re}(\bar h_i z)+|h_i|^2.
$$
写 $G_0(z)=G(z,|z|^2)$。此时两个探针都是 $z$，因而
$$
                    T(D)=\mathbb E |p(z)|^2
                                     \operatorname{tr}(D G_0(z))G_0(z).
                                                                    \tag{1}
$$
而普通路权有内部体积公式
$$
 \begin{aligned}
 K&=\sum_{A\subseteq S}|A|!\,
                        \mathbb E\!\prod_{i\notin A}|z+h_i|^2\\
  &=\mathbb E\int_0^\infty e^{-s}\prod_{i\in S}(|z+h_i|^2+s)\,ds\\
  &=\int_{q>|z|^2} e^{-q}\prod_{i\in S} L_i(z,q)\,\frac{d^2z\,dq}{\pi}.
 \end{aligned}                                                       \tag{2}
$$
第一式按有向简单路的内点集 $A$ 分组，内部点的每种次序给出一条路。第二式展开乘积并用 Gamma 积分，末式换元 $q=|z|^2+s$。

## 一个二阶行列式的积分

在二阶 Hermitian 矩阵实向量空间上使用内积 $\langle D,E\rangle=\operatorname{tr}(DE)$，置 $JD=\operatorname{adj}D$。在二阶时 $J$ 是自伴的线性对合，$2\det D=\langle D,JD\rangle$，正负惯性为 $(1,3)$。考虑
$$
 \mathcal H(D)=\int e^{-q}\prod_{i\in S} (L_i(z,q))_+
       \det(G(z,q)+JD)\,\mathbf1_{\{G(z,q)+JD\succ0\}}\,
                                      \frac{d^2z\,dq}{\pi}.
$$
被积函数在 $(D,z,q)$ 上对数凹，因为正域是凸集，$L_i$ 仿射，正定锥上的对数行列式凹。由 Prékopa 定理，$\mathcal H$ 在零点附近正且对数凹。这里所有积分有限。确实，在 $D$ 充分小的固定邻域，矩阵右下元大于 $1/2$，其正定性要求 $q\ge c|z|^2-C_0$，其中 $c>0$。

沿任意 $D$ 取二阶微分。由
$$
   \det(G+\tau JD)
      = q-|z|^2+\tau\operatorname{tr}(DG)+\tau^2\det D,
$$
可得
$$
 \boxed{\quad
 \mathcal H''(0)[D,D]
    =\mathbb E |p(z)|^2\operatorname{tr}(D G_0(z))^2
                                    +2 K\det D
    =\langle D,(T+KJ)D\rangle .
 \quad}                                                             \tag{3}
$$
具体地，在此邻域正定指标乘行列式等于行列式的正部。对固定 $z$，$q$ 积分下限是上面仿射于 $q$ 的行列式的零点。第一次求导没有边界项，第二次时边界项在 $\tau=0$ 为 $\operatorname{tr}(D G_0(z))^2$ 乘原权 $e^{-|z|^2}|p(z)|^2$，而内点项由 (2) 给出。各 $(L_i)_+$ 连续即可。两次微分后的边界和内部积分都由高斯衰减乘多项式控制。

## 惯性与探针判据

由对数凹性，$\mathcal H''(0)$ 至多有一个正特征值。另一方面，(1) 给出 $T$ 自伴正定，因为实多项式 $\operatorname{tr}(D G_0(z))$ 只有当 $D=0$ 时才恒为零。令
$$
                          B=T^{1/2}J T^{1/2}.
$$
它有一个正特征值 $\lambda_0$ 和三个负特征值 $\lambda_1,\lambda_2,\lambda_3$，而且迹为零。事实上 $\operatorname{Tr} B=\operatorname{Tr}(JT)$，由 (1)，后者等于 $\mathbb E |p(z)|^2 \langle G_0(z),J G_0(z)\rangle=0$。这里 $\operatorname{Tr}$ 指四维实向量空间上的算子迹。

因 $T+KJ=T^{1/2}(I+K B^{-1})T^{1/2}$，由 (3) 和惯性，三个负特征值都满足 $|\lambda_i|\le K$。置 $k_*=\max_{1\le i\le 3}|\lambda_i|$。由迹为零又知 $\lambda_0\ge k_*$。因此 $B-k_*^2 B^{-1}\succeq0$。这给出
$$
 \begin{aligned}
 2\det T(D)-2k_*^2\det D
     &=\langle T^{1/2}D,\,(B-k_*^2B^{-1})T^{1/2}D\rangle
       \ge0 .
 \end{aligned}
$$
当 $\det D<0$，把 $k_*$ 增加到 $K$ 仍然成立。这正是[行列式判据 (3)](two-probe.md#三种写法)。

## 允许内点独立噪声

若 $\xi_i=t_i z+\eta_i$，$i\in S$，各 $\eta_i$ 为独立中心圆复高斯，方差 $\sigma_i^2$，并与 $z$ 独立，仍令两个探针是 $t_a z,t_b z$，则同一证明成立。先取 $t_i>0$ 并如前缩放。对 $z$ 条件化，在 (1) 把 $|p(z)|^2$ 换成
$\prod_{i\in S}(|z+h_i/t_i|^2+\sigma_i^2/t_i^2)$。
简单路不使用自环，因而 (2) 的 $L_i$ 只多出相同的非负常数。对数凹性与迹计算均不变。

这里用到了两个探针同属一个高斯方向。任意高秩的共同协方差一般不满足该条件。

也可对两个探针分别加独立噪声。先只给 $X$ 加与其余变量独立的中心噪声，则[奇异值判据 (4)](two-probe.md#三种写法)中 $E,L$ 不变，$M_x^*M_x$ 加上探针噪声方差乘恒等矩阵。因平方根凹，两奇异值的差只会减小，而 $K$ 不变。再用该判据与对称的混合导数界的等价，交换两探针后同理处理 $Y$。综上，$C=tt^{\mathsf T}+\operatorname{diag}(\sigma_i^2)$ 且 $t_i\ge0$ 的情形均在结论之内。
