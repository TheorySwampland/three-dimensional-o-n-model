# 固定半径的圆周磁响应中合并两枚同号荷

研究推导，待复核。有限圆周图，$x_i=\cos\theta_i$，$y_i=\sin\theta_i$，指数
$$
        \sum_{ij} K_{ij}\cos(\theta_i-\theta_j)+\sum_i H_i x_i
$$
的系数皆非负，记 $\partial$ 为朝任意非负场方向的导数。固定一条真边 $e=ij$，$K=K_{ij}>0$。则
$$
 \boxed{\quad
       0\le\partial E\cos(\theta_i-\theta_j)
          \le\partial E\cos(\theta_i+\theta_j)
          \le \left(K+\frac4K\right)
                      (\partial E\cos 2\theta_i+\partial E\cos2\theta_j).
       \quad}                                                       \tag{1}
$$
对其它场和键都不要求上界。不使用估计的图直径。这里的导数测一份实际增场，包含非零背景。

## 双角的单项比较

只需 $\partial=\partial_{H_f}$，允许 $f=i,j$。把非负实场当作连到固定零角的键。给各条边分配非负整数 $n$，令
$$
     W_n=\prod_{b=uv}\cos^{n_b}(\theta_u-\theta_v),\qquad
     w_n=\prod_b\frac{(2K_b)^{n_b}}{n_b!},\qquad
     I_n(L)=\int\sin L\, y_f W_n\,d\theta
$$
其中 $K_b$ 含场边强，$d\theta$ 是独立 Haar 概率。用[两份角的和差变换](../anisotropy/replica.md#逐点展开)，两份指数之和给 $2K_b$ 乘两个余弦，两个差插入各给两个正弦，故
$$
               Z^2\partial E\cos L=2\sum_n w_n I_n(L)^2 .           \tag{2}
$$
对 $L=\theta_i\pm\theta_j$ 有 $I_n(L)=A_n\pm B_n$，其中
$$
        A_n=\int y_i x_j y_f W_n\,d\theta,\qquad
        B_n=\int x_i y_j y_f W_n\,d\theta .
$$
按每条边 $x_u x_v+y_u y_v$ 展开后各项非负，故 $|A_n-B_n|\le A_n+B_n$。

当 $n_e\ge1$，用
$$
       2\sin(\theta_i+\theta_j)\cos(\theta_i-\theta_j)
                        =\sin2\theta_i+\sin2\theta_j
$$
去掉一枚 $e$。设 $\delta_e$ 只在 $e$ 取一，则
$$
       w_n (A_n+B_n)^2
          \le K w_{n-\delta_e}
                 \big[I_{n-\delta_e}(2\theta_i)^2+
                       I_{n-\delta_e}(2\theta_j)^2\big].
$$
这里权比是 $2K/n_e$。

## 零枚时添一枚

有更一般的单项下界
$$
       I_{n+\delta_e}(2\theta_i)\ge A_n/2,\qquad
       I_{n+\delta_e}(2\theta_j)\ge B_n/2 .                         \tag{3}
$$
证明第一式。在新边只取 $x_i x_j$，另一项的积分非负，故至少保留
$$
                  2\int x_i^2 y_i x_j y_f W_n\,d\theta .
$$
在 $A_n$ 中留下 $i$ 不积分，在其它点按圆周实坐标的偶矩作配对，每项都是正系数。外部固定角及 $x_j$ 都只给 $x$ 指标，唯一的 $y_f$ 必连到 $i$，或已在 $i$。两端都回到 $i$ 的线给 $x_i^2+y_i^2=1$，闭圈给二。故余下非零项在 $i$ 只读 $y_i^2 x_i^{2m}$，$m\ge0$。插入 $x_i^2$ 的积分比为
$$
               \frac{2m+1}{2m+4}\ge\frac14 .
$$
因此得到 (3)。换端即得另一式。现在对 $n_e=0$ 用 $w_{n+\delta_e}=2K w_n$，则 $w_n(A_n+B_n)^2$ 至多为新表的两端平方和乘 $4w_{n+\delta_e}/K$。两种移动分别是一对一，合入 (2) 即证 (1)。

若 $\partial$ 换成改变某根普通键，单角积分会多出 $\sin(\theta_k-\theta_l)$，其中两个实坐标项的符号相反。(3) 的实配对只适用于这里的一枚同向场测试。
