# 整列读数直接用二次谐波作试验

**研究推导，待复核。** 取[整列的 Ising 试验](column.md)的图，给定任意一份强平面外的精确或高斯记录。新的步骤是只给定 $X$ 符号以外的数据，改用[置换圈矩估计](cycle.md)。这样整列上界中额外出现的尺度从一次变成二次。

## 结论

令 $z_i=X_i+\mathrm i W_i$，$F_i=\Re z_i^2=X_i^2-W_i^2$。给定记录后的读数为
$$
    x_i=\langle X_i\rangle,\quad A_i=\langle F_i\rangle,\quad
    K_{ik}=\langle W_iW_k\rangle,\quad H_{ij}=\langle X_i W_i W_j\rangle .
$$
对任意非负实表 $c$、任意 $j$ 及固定整数 $l\ge1$ 有
$$
 \boxed{\quad
      \sum_i c_i H_{ij}
       \le C_l\, x_j^{\,1-1/(2l)}\left[
         \sum_i c_i x_i^2+
                    \left(\sum_{ik} c_i c_k K_{ik}^2\right)^{1/2}\right].
      \quad}                                                       \tag{1}
$$
精确记录可由高斯惩罚取极限。无需任意未读轴的二点单调。

确实，强平面同号荷非负，故
$$
       0\le 2 H_{ij}\le
        2 H_{ij}+\langle z_i^2 z_j\rangle=\langle X_j F_i\rangle .
$$
第一项非负可直接由 $X,W$ 的两个符号图得到。将所有 $X$ 的绝对值和其它坐标给定，$p_j$ 表示此时 $X_j$ 的条件均值。有 $p_j\in[0,1]$，$\langle p_j\rangle=x_j$，且 $F_i$ 可读。于是
$$
      2\sum c_i H_{ij}\le
          \left\langle p_j\sum_i c_i F_i\right\rangle
            \le x_j^{\,1-1/(2l)} \left\|\sum_i c_iF_i\right\|_{2l}.
$$
对条件图用[系数估计 (1)](cycle.md#有限图的一个系数估计)。在列表的同一个位置上核的界是 $2x_i^2$，其它两处的界为 $2x_i x_k+2K_{ik}$，用[同号荷的二元行列式](product.md#二元行列式)即可。按圈求和，如[块内读数 (2)](cycle.md#块内的置换圈)，现在 $x_i$ 不必相等，得到 (1)。这里已经没有外层振幅的条件二点乘积。

也可使用统一的对数因子。列表长 $n=2l$，在[系数估计 (1)](cycle.md)的证明中，给定二次量 $L^2+D=1$，取 $t=\sqrt n$，估计 $\prod_{a=1}^n Z_a^2$ 对应项只需要乘 $2^n$。故该文的常数 $C_n$ 可取 $(C/n)^n$。矩阵乘对角元配平后，$c^{\mathsf T}C c=n$，匹配所失至多 $(2n^2)^n$。最后按所有置换求和至多再付 $n!$。因此 (1) 的 $C_l$ 可取 $C l^3$。取 $l=\lceil\log(2/x_j)\rceil$，即把 (1) 中 $x_j^{1-1/(2l)}$ 换成 $x_j\log^3(2/x_j)$，常数绝对。

## 第一端点的例外数

用[同一列上的检验](pair.md#同一列上的两个检验)前的谱分离 (4)。在 $x_i\asymp z,\ v_i=v$ 的一档上，固定第二端 $j$。不满足
$$
             H_{ij}\le C x_j\log^3(2/x_j)\,(z^2+v)                  \tag{2}
$$
的第一端点个数至多 $C/[r^2(z^2+v)^2]$。

这是因为若取这些例外点的指示为 $c$，$b=\sum c_i$，则
$$
            \sum_{ik} c_i c_k K_{ik}^2
                       \le C v^2 b^2+C b/r^2.
$$
确实将 $K^{1/2}=U_v+R_v$ 的列只留在这些点。两个 $U_v$ 的乘积逐项至多 $4v$，其余项在计算 Hilbert–Schmidt 范数时对一个 $R_v$ 用算子范数 $C/r$，另一因子用列长的平方和 $O(b)$ 即可。代入 (1) 的对数版，取 (2) 常数足够大就得例外数。在此处沿用原文的同一 $r$，未利用大谱尾与 $v$ 的其它关系。
