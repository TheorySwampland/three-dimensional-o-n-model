# 四元数块的高斯分解只读出横向副本

**研究推导，待复核。** 用[实根余弦](cosine.md)表示一张有限条件圆周图。下面的同一份高斯表可在两侧取不同耦合。高斯混沌中一条普通边的总次数，有条件于第一坐标的第二坐标 Ising 流的精确读数。这个说法只涉及对所有辅助变量平均后的内积。

## 混合内积

记 $x_i=X_i/r_i$，$y_i=Y_i/r_i$，$c_e=\beta_{ij}r_i r_j/2$。与[谱平均](average.md#同步平移和有界频率)相同，对每个底点取 $m$ 个槽，根由每个点自己的 $F_i$ 给出。允许各点另加固定有界实对角平移，以下省略。用 $\omega$ 表示普通块的标准实高斯变量，故每对异点槽的四元数块为 $\sqrt{c_e}\,\omega_{ab}/2$。用 $U$ 表示槽上的点表 $u$，允许读复数。写
$$
         p_c(u;\omega)=
            \left(\prod_i b_i\right)
                \operatorname{Pf}\big[(U+\mathrm i C)J\big],
       \qquad J=\bigoplus_a
                         \begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$
此处用四元数的复块表示。角及多项式的随机量在两侧共用。

对 $c_e,c'_e\ge0$，两份标准高斯 $\omega,\omega'$ 的对应分量在底边 $e$ 上相关 $t_e\in[-1,1]$，不同分量的对仍独立。则有
$$
 \boxed{\quad
 \begin{aligned}
 &\lim_{m\to\infty}
       \mathbb E_0 p_c(u;\omega)\overline{p_{c'}(v;\omega')}\\
 &\quad=\int \exp\left(
      \sum_i (u_i+\bar v_i)x_i+
      \sum_{e=ij}\big[(c_e+c'_e)x_i x_j+
                    2t_e\sqrt{c_e c'_e}\,y_i y_j\big]\right)
                           \prod_i d\sigma_i .
 \end{aligned}
 \quad}                                                            \tag{1}
$$
$d\sigma_i$ 为均匀圆周概率。可对 $u,\bar v,t$ 作任意固定次导数。特别取相同普通耦合，$t$ 只作用于第二分量。

## 分解高斯协方差

先把每个普通四元数块的四个实坐标记为变量 $q_{ab}$，不用标准化。对每个槽先引入独立标量 $u_a$。则
$$
              \Delta_{q_{ab}}p=8\partial_{u_a}\partial_{u_b}p .    \tag{2}
$$
确实两槽在 Pfaffian 里各只有两根标量腿。$q_{ab}$ 的二次项必须将两槽直接配满。这个项对其余变量的系数与 $u_a u_b$ 的系数相同，因为单独两槽的 Pfaffian 等于
$$
                 (u_a+\mathrm i t_a)(u_b+\mathrm i t_b)+|q_{ab}|^2 ,
$$
这里 $t_a,t_b$ 仅在这行表示对角根。移动两槽到最前不改符号。实四维的 $|q_{ab}|^2$ 的 Laplace 算子给出八，即证 (2)。将同底点参数合并后，对 $a,b$ 求和，右侧就是 $8\partial_{u_i}\partial_{u_j}p$。

在混合期望中先把交叉协方差的四倍 $z_e$ 当成形式参数，两边边缘方差的四倍分别记 $c_e,c'_e$。高斯平均是有限多项式微分算子的指数，形式上三组参数可任意取值。关于 $c_e$、$c'_e$ 的导数由 (2) 分别等于
$$
              \partial_{u_i}\partial_{u_j},\qquad
              \partial_{\bar v_i}\partial_{\bar v_j}.
$$
其中 $1/8$ 是方差微分时的 $1/2$ 和每个实坐标的 $1/4$。记两边参数相同且 $z_e=c_e=c'_e$ 时的期望为 $B_m(c;u,\bar v)$，两份高斯可直接取相同。一般混合期望因而精确等于
$$
     \exp\left(\sum_{e=ij}
          [(c_e-z_e)\partial_{u_i}\partial_{u_j}
           +(c'_e-z_e)\partial_{\bar v_i}\partial_{\bar v_j}]\right)
                           B_m(z;u,\bar v).                         \tag{3}
$$

说明 $B_m$ 的极限及 (3) 的一致控制。若 $v=u$ 且 $u_i$ 允许复数，实部给[实根表示](cosine.md#非对角块与正性)的第一轴场，虚部给第三轴的负向参数。该项的单槽平移只在同底点合并。由多项式恒等式，可将两变量 $u_i,\bar v_i$ 独立化，第一轴参数换成 $(u_i+\bar v_i)/2$，第三轴参数换成 $-(u_i-\bar v_i)/(2\mathrm i)$。在 $B_m$ 的外代数展开中，各次场导数只插入 $S_i^1\pm \mathrm i S_i^3$。因而每根这样的腿至多付二，普通边仍按三分量的绝对指数控制，这是[单点泛函界](cosine.md#取最高次的单点泛函)。该界也控制 (3) 的绝对指数展开，在全部参数的复紧集上一致。第三轴的任何正次项逐项消失，故 $B_m(z;u,\bar v)$ 趋于两轴相同耦合 $2z_e$、纵场 $u_i+\bar v_i$ 的圆周配分。在极限中 (3) 的所有导数只添 $x_i x_j$。代入 $z_e=t_e\sqrt{c_e c'_e}$ 即得 (1)。复紧集收敛还给固定次导数收敛。

## 多项式的等距映射

取相同普通耦合 $c=c'$，实 $u=v$，记这张条件图的配分和均值为 $Z,\langle\cdot\rangle$。对第一坐标的多项式 $f$ 定义
$$
              V_m f= Z^{-1/2} f(\partial_u)p_c(u;\omega).
$$
以 $\mathcal P_n$ 表示在每条底边 $e$ 的全部标准高斯变量上取 Hermite 总次数恰为 $n_e$ 的正交投影，保留所有其他随机量。于是
$$
   \boxed{\quad
     \lim_m \mathbb E_0 (\mathcal P_n V_m f)
                            \overline{(\mathcal P_n V_m g)}
         =\left\langle f(x)\bar g(x)\,
               \exp\left(-\sum_e 2 c_e y_i y_j\right)
               \prod_{e=ij}\frac{(2c_e y_i y_j)^{n_e}}{n_e!}
            \right\rangle .
   \quad}                                                          \tag{4}
$$
事实上标准高斯相关 $t_e$ 使第 $n_e$ 次内积乘 $t_e^{n_e}$，可把两个 Hermite 指数生成函数相乘取期望直接验证。对 (1) 取各 $t_e$ 的对应系数即可。右边在 $f=g$ 时非负，因为去掉第二坐标的边指数后，第二坐标符号逐点独立均匀，余项只留偶度。进一步给定 $x$，这些权就是耦合 $2c_e\sqrt{1-x_i^2}\sqrt{1-x_j^2}$ 的零场 Ising 偶流。取 $t_e=1$ 得
$$
       \lim_m\mathbb E_0 (V_m f)\overline{(V_m g)}
                               =\langle f(x)\bar g(x)\rangle .
$$
因此对每个 $f$，各混沌次数上的总平方质量也收敛到 (4) 的和。

最后若给每条边指定任意非负次数 $k_e$，记 $\nabla^k$ 为在各边的标准高斯变量上分别取 $k_e$ 阶导数，在两侧把同一批全部指标配合求和。由 (1) 在 $t=1$ 的导数，或由 (4) 和 Hermite 降阶公式，
$$
       \lim_m \mathbb E_0
            \langle\nabla^k V_m g,\nabla^k V_m f\rangle
                  =\left\langle f(x)\bar g(x)
                         \prod_{e=ij}(2c_e y_i y_j)^{k_e}\right\rangle.
$$
复内积第一项取共轭。这里对固定 $k$ 的结论来自一致的导数收敛，不只用次数概率的弱收敛。该式控制高斯变化对一侧波函数的代价。把两份归一化后的变化相减以读出真实变温，还要控制交叉项。
