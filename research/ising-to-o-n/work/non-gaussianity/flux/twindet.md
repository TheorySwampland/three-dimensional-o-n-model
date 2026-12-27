# 不同方向的二次场与任意多指定根

**研究推导，待复核。** [无迹二次词](twinword.md)给出任意阶的绝对收敛控制。这里将其用于格点上的矩阵值倾斜，同时保留任意给定的一批标记。无须所有矩阵可同时对角化。核用普通二点，若只掌握二荷纪录，尚须注意 $g_R/b_R$ 的损失。

## 结论

任意固定有限 $N\ge3$，有限零场铁磁单位球面图或其局部极限。$G_{ij}=\langle z_i\bar z_j\rangle$，$z=s^1+\mathrm i s^2$。每处给定一枚实或复对称无迹矩阵 $A_i$，只在有限个位置非零。另取 $k$ 枚带编号的根 $x_a$，各有一枚对称无迹矩阵 $T_a$，算子范数至多一。$q_a=s_{x_a}^{\mathsf T}T_a s_{x_a}$。各根允许重合，也允许在场的支撑内。

只在这些点构成的有限位置集上取矩阵。令
$$
     h_i=C_N\|A_i\|_{\rm op},\quad H=\operatorname{diag}(h),\quad
          L=H^{1/2}GH^{1/2},\qquad \|L\|_{\rm op}<1 ,
$$
其中 $C_N$ 取前页 (1) 的常数，复矩阵以实虚部展开，必要时将常数乘二。置
$$
     M=G+G H^{1/2}(I-L)^{-1}H^{1/2}G,\qquad
        B_{ab}=M_{x_ax_b}-\mathbf1_{a=b}G_{x_ax_a}.
$$
有
$$
    \boxed{\quad
       \left|\mathbb E\left[
             e^{\sum_i s_i^{\mathsf T} A_i s_i}
                            \prod_{a=1}^k q_a\right]\right|
        \le C_N^k\,
              \frac{e^{-\operatorname{tr}L}}{\det(I-L)}
                                      \operatorname{per} B .
               \quad}                                               \tag{1}
$$
空表时积和式取一。对实场，零场指数内的均值为零，故真实倾斜的归一化分母至少为一，右端也控制该倾斜后的指定根矩。对空表的任意实场，
$$
      \log\mathbb E e^{\sum_i s_i^{\mathsf T} A_i s_i}
                        \le \frac{\operatorname{tr} L^2}
                                      {2(1-\|L\|_{\rm op})}.
$$
由条件 Jensen，后式中先将整个二次和投影到任意一份资料仍成立。对 $k=2$，(1) 的最后一个因子是
$$
  M_{x_1x_2}^2+
       (M-G)_{x_1x_1}(M-G)_{x_2x_2}.
$$
这是未中心化矩的界。不能只凭本式将第二项从连通矩上界中删掉。

## 圈与根之间的路径

展开场的指数，把 $p$ 枚插入看成有编号的额外根，求位置时乘各自的 $h_i$，总和除以 $p!$。根据[积和式 (1)](twinword.md#有限图)，取绝对值以后的和由这些根和原指定根上的置换控制，禁止任何编号为不动点。所有上界项非负，允许重新分组。

未碰指定根的长度 $l$ 的圈给 $\operatorname{tr} L^l$，其中 $l\ge2$。除掉循环起点和同长圈的次序，所得总因子为
$$
        \exp\left(\sum_{l\ge2}\frac{\operatorname{tr}L^l}{l}\right)
                              =\frac{e^{-\operatorname{tr}L}}{\det(I-L)} .
$$
剩下的圈只看原根次序给出这 $k$ 枚根上的任一置换。每段 $a\to b$ 可穿过任意多个有序的额外根，求和给 $M_{x_ax_b}$。只有 $a=b$ 时禁止不经任何额外根就回到自己，故精确扣去 $G_{x_ax_a}$。不同编号而位置相同不作此扣除。各段中的插入和游离圈分配编号的多项式系数正由 $p!$ 消去，合计得到 (1)。$G$ 半正定，故 $\operatorname{tr}L^l\le\|L\|_{\rm op}^{l-2}\operatorname{tr}L^2$，给出空表的对数界。
