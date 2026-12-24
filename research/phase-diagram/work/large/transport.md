# 任意边界的整格逐点输运

研究推导，待复核。固定 $|\beta-NG_0|\le C_0$，沿用[局部估计](limit.md)的 $G=U/G_0$，$M_N=\sqrt N/\log^4(2N)$，$R_*=\min\{R,M_N\}$。令 $\phi_i$ 为全格中心高斯向量场，协方差
$$
       \mathbb E\phi_i^a\phi_j^b=N^{-1}\mathbf1_{a=b}G(i-j).
$$

## 结论

在 $Q_R$ 外任意确定性边界下，存在一个同时耦合满足
$$
          \boxed{\qquad \sup_{i\in Q_{R/2}}
                         \mathbb E|s_i-\phi_i|^2\le C/R_* .\qquad}     \tag{1}
$$
常数与窗口点数无关。对任意无限体积 Gibbs 态，存在**整格**耦合，右边为 $C/M_N$，上确界取全格。因此在所有候选阈值，任意两个、包括非平移不变的 Gibbs 态之间都有一个耦合，使每个点的均方根距离至多 $C N^{-1/4}\log^2(2N)$。同一态的一点均值的范数也有此界。这里用单位自旋的欧氏距离；(1) 不控制放大 $\sqrt N$ 后单个方向的整体偏移。

## 一组局部向量

以下只处理 $R_*$ 大的情形。记 $P_i=I-s_i s_i^{\mathsf T}$，$b'=\beta/(N-1)$，$e_i=\sum_{j\sim i}s_i\cdot s_j$。取 $D=Q_{\lfloor 2R/3\rfloor}$，对 $i\in D$ 置
$$
          Y_i=s_i-b'P_i\sum_{j\sim i}s_j .
$$
球面分部给任意光滑实读数
$$
     \mathbb E[Y_i f]=\frac1{N-1}\mathbb E[P_i\nabla_i f],\qquad
               \mathbb E[Y_i\cdot s_j]=\mathbf1_{i=j}.
$$
特别 $\mathbb E Y_i=0$。Gram 阵 $B_{ij}=\mathbb E(Y_i\cdot Y_j)$ 的各元为
$$
 B_{ii}=1+b'\mathbb E e_i,\qquad
 B_{ij}=-\frac{b'}{N-1}\mathbb E[N-2+C_{ij}^2]\quad(i\sim j),
 \qquad B_{ij}=0\quad(i\ne j,\ i\not\sim j).
$$
确实同点导数的径向部分被 $P_i$ 消掉，异点用 $\operatorname{tr}(P_iP_j)=N-2+C_{ij}^2$。由[固定距离的点积估计 (1)](limit.md#结论)和平移内盒，所有对角元距 $6G_0$ 至多 $C/R_*^2$，邻边距 $-G_0$ 至多 $C/N$。取足够大的固定 $A$，按二次型有
$$
                B\preceq K^{-1},\qquad
      K=(G_0\mathcal L_D+A R_*^{-2}I)^{-1}
$$
其中取 Dirichlet 边界。写 $F=Q_{R/2}$。对 $i\in F$，
$$
       1-K_{ii}\le C/R_*,\qquad
       \sum_{j\in D}K_{ij}^2\le C R_*,
       \qquad U_i=s_i-\sum_{j\in D} K_{ij}Y_j,\qquad
       \mathbb E|U_i|^2\le 1-K_{ii}.                                 \tag{2}
$$
前两式由全格带质量的格林核、出盒损失 $O(1/R)$ 以及三维 Fourier 积分得到。末式展开平方用 $K B K\preceq K$。这里 $U_i$ 表示随机余项，区别于格林核 $U(x)$。

## 在同一条高斯插值上逐点估计

置 $X=s_F$，$\Sigma=N^{-1} K_{FF}\otimes I_N$，$\tau_{ij}=K_{ij}P_j/(N-1)$ 为分块阵。对任意光滑测试 $f$，
$$
        \mathbb E[X_i f(X)]=\mathbb E[U_i f(X)]
                    +\sum_{j\in F}\mathbb E[\tau_{ij}\nabla_j f(X)] .
$$
由 $K_{FF}\succeq cI$，有
$$
 \|[(\tau-\Sigma)\Sigma^{-1/2}]_{i,\cdot}\|_{\rm HS}^2
         \le C N\sum_{j\in F}\|\tau_{ij}-\Sigma_{ij}\|_{\rm HS}^2
         \le (C/N)\sum_{j\in F}K_{ij}^2
         \le C R_*/N .                                                \tag{3}
$$
中间用到 $P_j$ 只少一个维度。

取独立 $Z\sim\mathcal N(0,\Sigma)$，$0<t<1$，令 $X_t=t X+\sqrt{1-t^2}Z$。其律沿速度
$v(t,y)=\mathbb E[X-tZ/\sqrt{1-t^2}\mid X_t=y]$ 满足连续性方程。分别对 $X,Z$ 分部，得到
$$
     v_i(t,X_t)=\mathbb E\left[U_i+
       \frac{t}{\sqrt{1-t^2}}
             [(\tau-\Sigma)\Sigma^{-1} Z]_i\ \middle|\ X_t\right].
$$
因而由 (2)、(3) 和独立性，
$$
       \big(\mathbb E|v_i(t,X_t)|^2\big)^{1/2}
          \le C R_*^{-1/2}
                    + C \sqrt{R_*/N}\, t/\sqrt{1-t^2}.
$$
此界在 $t$ 上的积分至多 $C/\sqrt{R_*}$。为明确同时耦合，可在 $0\le t\le a<1$ 从 $Z$ 的律沿 $v$ 解常微分方程。速度为高斯卷积的条件均值与线性场的和，因 $X$ 有界，在每个这样的时间段全局 Lipschitz（常数可依赖体积和 $a$），故流的各时刻边缘恰为 $X_t$ 的律。逐坐标用 Minkowski，送 $a\uparrow1$ 时各点都在 $L^2$ 中有极限，即为所需的单一耦合。

最后，$G_{FF}-K_{FF}\succeq0$，可在高斯端加入独立差核除以 $N$ 的各坐标高斯场，增量每点均方至多 $C/R_*$。这个矩阵序也可由两种 Dirichlet 能量的变分公式直接得到。于是 (1) 成立。无限体积时先在任意固定有限窗上用 DLR 对外部条件律取混合，或直接在 Gibbs 态中使用同一局部分部。各边缘固定，取耦合的弱极限即得整格版本。任意两态在同一个高斯场上条件独立拼接即可。
