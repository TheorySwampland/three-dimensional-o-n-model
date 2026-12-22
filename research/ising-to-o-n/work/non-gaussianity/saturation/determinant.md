# 第一次条件时间误差只用余张量的满阶矩

**研究推导，待复核。** 采用[全实源取等](shift.md)及[两条指定桥](pair.md)的 W、可积纪录、$N\ge3$。不要求 $K_0=0$。取一条或两条指定桥，端窗光滑紧支、非负且非零。乘积质量为 $M>0$，下文把未归一联合测度除以 $M$，写 $\mathbb E_*$ 为归一后期望。$Y$ 为全部末图磁场，$E^*$ 为末图无迹余张量，$L$ 为所选桥的空间占用之和。$E$ 为原图余张量，$B$ 为各自独立的归一参考桥占用之和，右侧将 $E$ 与 $B$ 取独立。先固定一个非负光滑紧支窗 $v$，各个占用和余张量如不写空间窗均在 $v$ 上测试。

## 条件行列式

取实对称无迹矩阵 $T$ 与实数 $z$。令
$$
      D_n(z,T;Y)
         =\mathbb E_*[(zL+E_T^*)^n\mid Y]
                                  -\mathbb E[(zB+E_T)^n].
$$
则各 $D_n$ 都是条件系数的齐次多项式，满足
$$
             \boxed{\quad
             D_n(z,T;Y)=\det(z I-T)\,R_{n-N}(z,T;Y).
                    \quad}                                           \tag{1}
$$
负次数的商为零。特别记
$$
                  d_v(Y)=\mathbb E_*[L^N\mid Y]-\mathbb E B^N ,
$$
则
$$
 \boxed{\quad
  \mathbb E_*[(E_T^*)^N\mid Y]-\mathbb E E_T^N
                                     =(-1)^N\det(T)\,d_v(Y).
          \quad}                                                     \tag{2}
$$
右侧不含任何磁场的 Wick 平方。对一条桥，再对 $Y$ 积分得到
$$
          \frac M{N!}\mathbb E_* d_v(Y)
                =\int\delta_{gh}(\mathbf x)\prod_i v(x_i)\,d\mathbf x,
$$
其中 $\delta_{gh}$ 是[各时间次序的共同误差](../permutation/common.md)。多个空间窗的无序混合版本由 $v$ 极化取得。

确实对一切 $n$，由[单桥 (1)](shift.md#结论)或[双桥 (1)](pair.md#结论)，$D_n(\lambda,T;Y)=0$ 于 $T$ 的每一个特征值 $\lambda$。先取简单谱矩阵的可数稠密表，使等式在同一个满测集成立。以首一多项式 $\det(zI-T)$ 对 $z$ 做带余除法。余数次数小于 $N$，在每一个简单谱测试上有 $N$ 个不同的根，故在稠密表上全零。余数系数是 $T$ 的多项式，因此处处为零。这给 (1)。读 $n=N$ 的 $z^N$ 项，再令 $z=0$，得 (2)。

## 用两轴方向的矩控制第一项

写 $T_{ij}=e_i e_j^{\mathsf T}+e_j e_i^{\mathsf T}$，记 $R_{ij}^*=E_{T_{ij}}^*$，$R_{ij}=E_{T_{ij}}$。令 $N+1$ 号颜色表示一号。则
$$
       \boxed{\quad
         d_v(Y)=-\frac{N!}{2}
               \left[
                  \mathbb E_*\left[\prod_{j=1}^N R_{j,j+1}^*
                                                     \ \middle|\ Y\right]
                                 -\mathbb E\prod_{j=1}^N R_{j,j+1}
               \right].
         \quad}                                                      \tag{3}
$$
在 (2) 用 $T=\sum_j s_j T_{j,j+1}$ 取 $\prod_j s_j$ 的系数即可。行列式中只有两种环向置换，各给 $(-1)^{N-1}$。因 $N\ge3$，所有边互异。

每个 $T_{ij}$ 有零特征值，所以 $R_{ij}^*$ 给定 $Y$ 后的条件律都是原 $R_{ij}$ 律。由旋转和条件 Hölder，
$$
              \|d_v\|_\infty\le N!\,\mathbb E|R_{12}|^N .             \tag{4}
$$
给定任一单个紧区，$|v|\le1$，对每个 $\epsilon>0$ 小于一，又有
$$
        \|d_v\|_\infty\le C_\epsilon
                      \big((v,v)_{K_0}\big)^{1-\epsilon}.
$$
确实 $\mathbb E R_{12}^2=(v,v)_{K_0}/2$，而固定高矩由[原图阶乘估计](../frequency/residual.md#阶乘增长)和高斯二阶型的高矩一致控制，选充分高的阶数插值即可。若 $N$ 偶，还可在 (2) 用 $T$ 取对角各半 $+1,-1$；由于两侧所取 $N$ 次矩都非负，得到
$$
               (-1)^{N/2}d_v(Y)\ge-\mathbb E E_T^N .
$$

## 全部 Laplace 读数的条件误差

还有一个不截断次数的估计。对任意 $s\ge0$，有
$$
      \boxed{\quad
      \left\|\mathbb E_*[e^{-sL}\mid Y]-\mathbb E e^{-s B}\right\|_\infty
                       \le \sqrt{2}\,s\sqrt{(v,v)_{K_0}} .
               \quad}                                                \tag{5}
$$
取 $T=\operatorname{diag}(1,-1,0,\ldots)$，同时用它的 $0,1$ 两个特征值。给定 $Y$ 后，$E_T^*$ 的律即为 $E_T$，$E_T^*+L$ 的律为独立和 $E_T+B$。这两条分别是小实指数给出的全分布等式，不要求 $s$ 在指数矩范围内。把半轴的 $e^{-s x}$ 在负半轴延拓为常数一，所得函数有界且 Lipschitz 常数为 $s$。先从 $L$ 加上 $E_T^*$，再从独立和删掉 $E_T$，两处代价合计至多
$2s\mathbb E|E_T|\le\sqrt{2}s\sqrt{(v,v)_{K_0}}$。
同一证明允许任意 Lipschitz 测试，把 $s$ 换为其 Lipschitz 常数。使用 $L,B$ 的非负性只是为了选择这个有界延拓。

例如 $G$ 为牛顿核，若存在支在某个闭盒内部的一列光滑非负势窗 $v_j$，其参考命中差
$G(g,h)-G_{v_j}(g,h)$
趋于该盒的布朗命中质量，且 $(v_j,v_j)_{K_0}\to0$，则单桥的[真实命中上界](../polar/range.md#固定纵场下的预测)在零场取等。直接对每个 $v_j$ 用 (5) 的 $s=1$，再由 $1-e^{-L(v_j)}$ 下控命中指示即可。这个例子的势窗条件尚未在一般余核上证明。
