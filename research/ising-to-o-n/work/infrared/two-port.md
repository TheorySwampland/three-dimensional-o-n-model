# 同圈事件的两端收缩与环汤

取[添标判据](same-cycle.md)的 $A,D=A^{-1},N=2\alpha$。指定两个不同标签 $i,j$，令 $S$ 为其余标签。矩阵 $T$ 为对角形式变量，先只在 $S$ 有变量，$[S]$ 表示提取 $\prod_{l\in S}t_l$ 的系数。置
$$
 K=(D-T)^{-1},\qquad Z=\det(I-AT)^{-\alpha},\qquad C=K_{ij}.
$$
所有形式幂级数在零附近均收敛。为便于再加一枚标记，下述公式中允许在 $A$ 保留不取系数的辅助点。此时所考察的置换只在标记指标诱导的协方差上。

## 两端的三种矩

设 $X$ 为单列协方差 $A$、有 $N$ 个独立分量的中心高斯场。令 $Y_l=X_l+y,\ z=|y|^2/2$，定义
$$
 \begin{aligned}
 F(z)&=\mathbb E\prod_{\ell\in S\cup\{i,j\}}\frac{|Y_\ell|^2}{2},\\
 G(z)&=\mathbb E\left[
       \frac{N(Y_i\cdot Y_j)^2-|Y_i|^2 |Y_j|^2}{4(N-1)}
                          \prod_{\ell\in S}\frac{|Y_\ell|^2}{2}\right],\\
 R&=T(I-AT)^{-1},\quad
 P(z)=Z\exp(z\mathbf1^\top R\mathbf1),\quad
       b=(I-AT)^{-1}\mathbf1 .
 \end{aligned}
$$
$F,G$ 都是首一多项式。精确地，
$$
 \begin{aligned}
 F(z)&=[S]P(z)
   \left[(\alpha K_{ii}+zb_i^2)(\alpha K_{jj}+zb_j^2)
                              +\alpha C^2+2z b_i b_j C\right],\\
 G(z)&=[S]P(z)
   \left[\alpha(\alpha+1)C^2+2(\alpha+1)z b_i b_j C+z^2 b_i^2 b_j^2\right],\\
 F(z)-G(z)&=[S]P(z)
   \left[\alpha^2(K_{ii}K_{jj}-C^2)
              +\alpha z (K_{ii} b_j^2+K_{jj} b_i^2-2C b_i b_j)\right].
 \end{aligned}                                                         \tag{1}
$$
确实给 $Y$ 乘 $\exp(\sum_\ell t_\ell |Y_\ell|^2/2)$，配方得总质量 $P(z)$，新协方差为 $K$，均值 $b_\ell y$。然后两端只需二、四阶高斯矩。$G$ 中两点各自的自配对消失，因为在每组向量变量上都是调和二次式。特别 $G$ 完全不依赖 $A_{ii},A_{jj}$。在 $z=0$，由[球谐读法 (5)](same-cycle.md#同圈概率是二阶球谐)，
$$
       F(0)=\operatorname{per}_\alpha A_{S+i+j},\qquad
          G(0)=(\alpha+1)L_{ij}(A_{S+i+j})F(0).                       \tag{2}
$$

## 非对称矩阵

在标记指标上作两次替换，先把第 $j$ 行换成第 $i$ 行，再把第 $i$ 列换成第 $j$ 列，记所得矩阵为 $B$。其 $i,j$ 主块的四个元素都为 $A_{ij}$，行到 $S$ 使用 $A_{iS}$，从 $S$ 来的列使用 $A_{Sj}$。对任意方阵 $U$，在其全指标集 $I$ 上定义
$$
  \mathcal F_U(z)=[I]\det(I_{\rm mat}-U T)^{-\alpha}
          \exp\big(z\mathbf1^\top T(I_{\rm mat}-U T)^{-1}\mathbf1\big).
$$
则
$$
             F(z)=\mathcal F_{A_{S+i+j}}(z),\qquad
             G(z)=\mathcal F_{B}(z).                                \tag{3}
$$
第一式由高斯配方得到。第二式把两行的变量并成 $s=t_i+t_j$，决不能先将 $B$ 对称化。实际上，在行列重复时，圈或路径每次到达该标签都可取两个副本之一。由分块求逆和行列式公式，增加这两行后，未取系数的级数为
$$
         P(z)(1-s C)^{-\alpha}
                    \exp\!\left(\frac{z s b_i b_j}{1-s C}\right).
$$
取 $[t_i t_j]$ 即在 $s=0$ 求二阶导，正是 (1) 中 $G$ 的表达式。在常数项处得到
$$
    (\alpha+1)L_{ij}(A_{S+i+j})=
           \frac{\operatorname{per}_\alpha B}
                {\operatorname{per}_\alpha A_{S+i+j}} .              \tag{4}
$$
(1) 的幂级数右边、(3)、(4) 允许所有实 $\alpha>0$，因为比较的是固定有限次数的系数，清分母后可从无限多个整数 $N=2\alpha$ 作多项式延拓。

## 公共协方差方向

暂取 $S+i+j$ 为全部指标。对任意 $U$，
$$
     \mathcal F_U'(0)=\frac1\alpha\,
                       \partial_{\mathbf1\mathbf1^\top}
                              \operatorname{per}_\alpha U .
$$
沿全一阵求行列式的导数即可。因此 (4) 给
$$
  (\alpha+1)\partial_{\mathbf1\mathbf1^\top}L_{ij}(A)
          =\alpha\left.\frac d{dz}\left(\frac{G(z)}{F(z)}\right)\right|_{z=0}.
                                                                         \tag{5}
$$
这说明只要比较 $G,F$ 的一次与常数项比值即可。全部相邻次数的比值不等式，或者全部零点逐个比较，都是额外要求。

## 访问两端的环汤

另取 $x$ 为未标记辅助点，将 $t_x$ 也计入 $T$。令
$$
 A_0(T)=Z(K_{ii}K_{jj}-C^2),\qquad
      B_0(T)=\frac{K_{ii}K_{jj}}{K_{ii}K_{jj}-C^2},\qquad
      R_0=A_0 B_0 .
$$
这里下标零只是级数名称，不表示取常数项。由 (1) 的 $z=0$ 情形，
$$
         L_{ij}(A_{S+i+j})
         =\frac{[S]R_0-[S]A_0}{(\alpha+1)[S]R_0-[S]A_0}.             \tag{6}
$$
故添加 $x$ 后同圈概率不减当且仅当
$$
             \frac{[S+x]R_0}{[S]R_0}
                       \ \ge\ \frac{[S+x]A_0}{[S]A_0}.                \tag{7}
$$

各级数确有非负系数。写 $D=\operatorname{diag}(d)-J$，$J$ 对称、非负、对角为零。对任意点集 $V$，有
$$
 -\log\det(D-T)_{VV}
  =-\sum_{\ell\in V}\log(d_\ell-t_\ell)
        +\sum_{m\ge1}\frac1m
            \operatorname{tr}\left[
              \operatorname{diag}\big((d_\ell-t_\ell)^{-1}\big)_{\ell\in V}
                      J_{VV}\right]^m.
$$
正定性和非负矩阵的谱半径公式保证在零附近绝对收敛。除去与 $T$ 无关的常数，右侧由单点项和正权闭游走组成。按 Jacobi 余子式公式，
$\log(K_{ii}K_{jj}-C^2)$ 正好保留访问 $i$ 或 $j$ 的项，而 $\log B_0$ 只保留同时访问 $i,j$ 的项。因此 $\log A_0$ 在原来全部闭游走的系数 $\alpha$ 上，对访问任一端点的部分另加一份，$\log R_0$ 再对同时访问两端的部分加一份。指数化即得所述正性。对这些对数级数作独立 Poisson 展开，这就是按访问两端的条件增加一份环汤。

式 (7) 提出了一个附加条件下的问题。标记 $S$ 指定了各点要取的平方自由系数，新增环可能承接一部分原本由其余环承接的标记。因而增加独立的正权环本身并不直接给出 (7)。

## 固定两端来回次数

取 $V$ 为 $i,j$ 以外的全部点，记
$$
       Q=(D-T)_{VV},\quad u=J_{Vi},\quad v=J_{Vj},
 \qquad
 \begin{aligned}
      a&=d_i-u^\top Q^{-1}u,\quad b=d_j-v^\top Q^{-1}v,\\
      c&=J_{ij}+u^\top Q^{-1}v .
 \end{aligned}
$$
此处 $a,b,c$ 是 $T$ 的函数。两端 Schur 补为
$\left(\begin{smallmatrix}a&-c\\-c&b\end{smallmatrix}\right)$。对 $m\ge0$ 设
$$
      W_m(T)=(\det Q)^{-\alpha}(ab)^{-\alpha-1-m} c^{2m}.
$$
去掉同一个正常数 $(\det D)^\alpha$ 后，
$$
     A_0=\sum_{m\ge0}\frac{(\alpha+1)_m}{m!}W_m,\qquad
     R_0=\sum_{m\ge0}\frac{(\alpha+2)_m}{m!}W_m .                      \tag{8}
$$
$(h)_m$ 为上升阶乘。$c^2<ab$ 在零处严格成立，故可逐项取系数。$W_m$ 都有非负系数，由逆矩阵的游走展开及标量二项级数即得。

以 $(\alpha+1)_m [S]W_m/m!$ 归一化为 $\rho_S(m)$，记相应均值为 $\bar m_S$。两组权重的比为 $1+m/(\alpha+1)$，因此
$$
          L_{ij}(A_{S+i+j})
                =\frac{\bar m_S}{(\alpha+1)(\alpha+\bar m_S)}.         \tag{9}
$$
也就是说，(7) 等价于 $\bar m_{S+x}\ge\bar m_S$。在 $c(0)>0$ 时，一个充分条件是
$$
            \frac{[S+x] W_m}{[S] W_m}
                           \quad\text{随 }m\text{ 不减}.              \tag{10}
$$
此时 (10) 左边给出 $\rho_{S+x}$ 关于 $\rho_S$ 的非归一化密度比。若 $c(0)=0$，两个标签不连通，(7) 为等式。一般的 (10) 或 (7) 仍须证明。
