# 两份共轴交乘已能以小斜率恢复整个三色矩阵

**研究推导，待复核。** 在[全变差小斜率恢复](extension.md)中，所需输入的数目可以降到两个标量场。判据是给定的实对称矩阵在 Jordan 乘积下生成什么空间。下文仍用独立三维牛顿场，在任一开集内局部讨论。

## 生成判据

令 $k\ge3$，$P=\tfrac12{:\mathbf X\mathbf X^{\mathsf T}:}$，$P_H=\operatorname{Tr}(HP)$。给定有限个实对称矩阵 $H_1,\ldots,H_d$，写 $\mathcal J$ 为包含它们且在
$$
                    H\circ K=\tfrac12(HK+KH)
$$
下封闭的最小实线性空间。只观察
$$
                D=(P_{H_1},\ldots,P_{H_d}).
$$
若 $\mathcal J$ 是全部实对称 $k$ 阶矩阵，则有一份共同满测集，其中任意两份样本满足
$$
       \boxed{\qquad
            D^1-D^0\ \text{各分量是局部有限测度}
                      \ \Longrightarrow\ P^1=P^0 .
                       \qquad}                                      \tag{1}
$$
故任意 $P$ 的 $L^p$ 可测函数均有[小斜率柱函数 (2)](extension.md#结论)逼近，只需读 $D$，$1\le p<\infty$。同一组矩阵方向在格点上用时，若 $H_j$ 无迹，则只需前述[纯牛顿纪录及格点单位](extension.md#格点)，不需要读任何有迹的格点量。

事实上，若两份样本的 $P_H$ 差是测度，则 $P_{H^2}$ 的差也是测度。由正交对角化及[相减时的测度 (5)](../thickness/recovery.md#相减时的测度)，平方提取正好给出这个结论。对 $H+K$ 使用同样的事实再减去两个平方，即可生成 $P_{H\circ K}$。有限维下只需预先固定有限次操作得到基，全部局部界与极限可在同一满测集上使用。因而对 $\mathcal J$ 内所有方向均有测度差，最后用[三色以上的结论 (3)](extension.md#结论)。由这些运算，$\mathcal J$ 内的一切读数同时是 $D$ 的局部可测函数。

## 两个具体选择

三色 $X,Y,Z$ 只须
$$
                      D_1={:XZ:},\qquad D_2={:YZ:}.
$$
用 $P_X=\tfrac12{:X^2:}$ 等记号，平方提取给
$$
      S(D_1)=P_X+P_Z,\qquad S(D_2)=P_Y+P_Z,\qquad
      S(D_1+D_2)-S(D_1)-S(D_2)={:XY:}.
$$
再对末项取平方得到 $P_X+P_Y$，该块内全部实对称矩阵都已经生成。更一般地在 $k$ 色上，只读一张连通图的每条边 $ab$ 上的 $\mathord{:}X_a X_b\mathord{:}$ 也足够。沿一条简单路用上面的混合公式依次缩短路径，就得到任意两色的交乘。最后任取三色得到各自的对角元。

对任意 $k\ge3$，两份标量输入的另一选择为
$$
              H=\operatorname{diag}(h_1,\ldots,h_k),\qquad
              K=uu^{\mathsf T}-I_k/k ,
$$
其中 $h_i$ 互异、非零且和为零，$u$ 为各分量非零的单位向量。对 $H$ 取无常数项的多项式，在 $0,h_1,\ldots,h_k$ 上插值得到每个坐标投影 $E_i$。对 $i\ne j$，$E_i\circ(K\circ E_j)$ 是 $(e_i e_j^{\mathsf T}+e_j e_i^{\mathsf T})$ 乘 $u_i u_j/4$，故 (1) 适用。$K$ 也可改成任何无迹对称矩阵，只要求其非零非对角元组成的图连通。可见只要给定全部轴的平方，再加一个斜轴的平方，就已足够。斜轴可任意接近某条固定轴，但在取极限时保持不变。

## 给定两个交乘的 Ward 式

沿[一根轴转向未读轴](ward.md#固定图)的约定，三根实轴含 $\sqrt2$，磁窗 $f,g$ 实，$m>0$。在任意有限零场铁磁图上令 $W$ 为各点
$$
                    r_i=(X_i Z_i,Y_i Z_i)
$$
的光滑函数，写 $(c_i,d_i)=m\nabla_{r_i}W$。同时转动 $X,Y$，令 $\mathcal R X=Y,\ \mathcal R Y=-X$。若 $J=X_fY_g$，则 $\mathbb E\mathcal R(JW)=0$ 给
$$
      \mathbb E (X_f X_g-Y_fY_g)W
           =\frac1m\sum_i\mathbb E X_fY_g(c_iY_i Z_i-d_i X_i Z_i).
                                                                    \tag{2}
$$
若另有第四轴 $U$，转动 $X,U$ 即得
$$
      \mathbb E (X_f X_g-U_fU_g)W
           =\frac1m\sum_i\mathbb E X_f U_g c_i U_i Z_i.             \tag{3}
$$
最后一条只含一份导数。

在[前页的三维条件](ward.md#三维必要条件)下，任取非负非零普通磁窗 $f,g$ 和有界非空开盒 $B$，记 $\mathcal C$ 为 $i/R\in B$ 的这些 $r_i$。则
$$
     \boxed{\qquad
       \lim_R\liminf_{\text{偶周期盒增大}}
       \frac1{m_R}\sum_{i/R\in B}
               \mathbb E|\mathbb E[X_fY_f Y_i Z_i\mid\mathcal C]|
                         =+\infty .
        \qquad}                                                     \tag{4}
$$
对 $N\ge4$，同样结论可把内层读数换成 $X_f U_g U_i Z_i$。这里使用的是条件平均的绝对值，读数本身的平均为零。

证明第一条时在 (2) 取 $g=f$，把 $W$ 用 (1) 及柱函数逼近取成恢复 $P_X(v)$ 的函数，$v$ 光滑非负非零、紧支在 $B$ 内。左侧可任意接近 $\int v(G*f)^2>0$。右侧 $|c_i|,|d_i|\le\epsilon$，且只在 $B$ 非零。对 $\mathcal C$ 条件化后，两份绝对值上界由交换 $X,Y$ 正好相等，得到 (4)。第二条直接用 (3) 及 $P_X(v)$ 的恢复，此时左侧可任意接近 $\int v(G*f)(G*g)>0$，不用交换端窗。
