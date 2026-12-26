# 在后一块更新时再读前一块

**研究推导，待复核。** 继续[贴边局部时钟](taper.md)的设定。在一条时间有序的传播链中，两个不同块的连接项含有**当前时刻的前一个块**。这里给出其联合矩。只用同一批时钟的双向条件熵。尚缺连接代价随空间距离的下降。

## 局部条件熵的延后

把[任意两张前沿](front.md#观测前沿)的精度记为 $0<u\le v$，时序上不必相邻。记
$$
  e(u,v)=d(Y^v\mid Y^u)+d(Y^u\mid Y^v),\qquad
  d_u(A)=d(Y^u|_A\mid Y^u|_{A^c}).
$$
这里 $d$ 用固定倾斜律 $\nu$，参考是整条路径的真律 $P$。对任意空间区域 $A$，
$$
          \boxed{\qquad d_v(A)\le d_u(A)+e(u,v).\qquad}             \tag{1}
$$
事实上把 $d_v(A)$ 写成同一张前沿的总相对熵减去 $A^c$ 上的相对熵。总相对熵的增加至多 $d(Y^v\mid Y^u)$。$A^c$ 的相对熵降低至多 $d(Y^u|_{A^c}\mid Y^v|_{A^c})$。给定较晚的 $A^c$，较早的同一区域按高斯桥生成，和较晚的 $A$ 在 $P$ 下条件独立。因此最后一项至多 $d(Y^u\mid Y^v)$。这没有对倾斜律作反向 Markov 假设。

对时序上互不交叠的若干段，各自从 $u$ 到 $v$，允许后一段起点与前段终点相同。按[正向、反向分别求和 (1)](front.md#观测前沿)，
$$
                    \sum e(u,v)\le2D(\nu\Vert P).                  \tag{2}
$$
同样允许有限重的时间交叠，按不交分组即可。

## 延后读数的联合费用

选取 $k$ 个不同步骤。第 $j$ 步的参考精度为 $t_j$，权为 $a_j$，原步骤的结束前沿为 $u_j$。另取一张较晚的前沿 $v_j\ge u_j$，各处精度至多 $T_j\ge t_j$。这些延后区间 $[u_j,v_j]$ 在时序上至多有固定交叠重数。写 $M(v)$ 为前沿 $v$ 的全表后验二阶矩。则对每个固定 $A$，
$$
  \boxed{\quad
    \log\mathbb E\exp\left(A\sum_j
     \frac{t_j}{(T_j/t_j)^{3/\beta}}
             \|\sqrt{a_j}\,M(v_j)\sqrt{a_j}\|_{\rm HS}\right)
                                           \le C_A k .
         \quad}                                                     \tag{3}
$$
特别当各 $T_j/t_j$ 有统一上界时，原有贴边指数矩在延后读数后仍成立。

用[贴边带](taper.md#一条贴边带的条件熵)中的 $A_0,A_1$，$h=2^{-l}$。令 $e_j$ 为第 $j$ 步自身两端的双向条件熵之和。由该文 (6) 及 (1)，
$$
       d_{v_j}(A_1)\le C h^{-m} e_j+C h^{-d}+e(u_j,v_j).
$$
这里 $d$ 为几何覆盖的次数，$m>d-\beta$ 为窗边消失的次数。
对 $A_0$ 在当前前沿 $v_j$ 上以精度 $L h^{-\beta} T_j$ 补观测，$L\ge1$。覆盖用半径 $c h (L T_j)^{-1/\beta}$ 的球，此球比[原覆盖](taper.md#汇总边界各层)小了 $(T_j/t_j)^{1/\beta}$ 倍，所需球数至多
$$
              C h^{-d} (L T_j/t_j)^{3/\beta}.
$$
故重复[真外部固定的 Fock 界 (3)](taper.md#任意形状的一条余量)，条件于 $A_1$ 以外的所有报告，$\sqrt g$ 的条件期望之对数至多为球数乘常数。用条件偶矩及熵变分得
$$
  \mathbb E_\nu t_j\|\Pi_l M(v_j)\Pi_l^\top\|_{\rm HS}
       \le \frac{C h^\beta t_j}{L T_j}
       \left[ h^{-m} e_j+ e(u_j,v_j)
                           + h^{-d}(L T_j/t_j)^{3/\beta}\right] .
$$
与贴边估计相同，每层乘 $h^m$ 后求和。式 (2) 分别用于原步骤和延后段，取 $L$ 充分大作熵变分即得 (3)。实际上分母上的 $3/\beta$ 可降至 $3/\beta-1$，因为上式前面的 $t_j/T_j$ 尚未用到。

## 一条有序的块链

取确定的有序链，按出现顺序编号 $1,\ldots,k$。参考精度 $t_j$ 非降，$w_j$ 表第 $j$ 步取的任意确定中间前沿，步内进度记为 $\lambda_j$。令
$$
  V_j=t_j\|\sqrt{a_j} C(w_j)\sqrt{a_j}\|_{\rm op},\qquad
  L_j=t_j\|\sqrt{a_j}C(w_j)\sqrt{a_{j-1}}\|_{\rm op}
                                          \quad(2\le j\le k) .
$$
$C(w)$ 为相应后验协方差。半正定性给
$$
   (t_{j-1}/t_j)^{3/(2\beta)}L_j
       \le\sqrt{V_j}
          \left(\frac{t_{j-1}}{(t_j/t_{j-1})^{3/\beta-1}}
                      \|\sqrt{a_{j-1}} C(w_j)\sqrt{a_{j-1}}\|_{\rm op}
              \right)^{1/2}.
$$
从第 $j-1$ 步结束至 $w_j$ 的区间互不交叠。故由 (3) 的改进指数，以及[各当前步 (2)](taper.md#局部时钟)，任一固定 $A$ 有
$$
 \log\mathbb E \exp\left(
        A\sum_j V_j+A\sum_{j\ge2}
                     (t_{j-1}/t_j)^{3/(2\beta)}L_j\right)\le C_A k .
                                                                    \tag{4}
$$
不要求各步之间空间靠近。将步内的微分多次重复都放到 $V_j$ 中，跨块只用一次 $L_j$。令 $V_j^*=\int_0^1 V_j\,d\lambda_j$。由 (4) 和 Jensen、Hölder，任一固定 $p$ 均有
$$
      \left\|\exp\left(\sum_j V_j^*\right)
                          \prod_{j\ge2} L_j\right\|_p
                 \le C_p^k(t_k/t_1)^{3/(2\beta)} .                  \tag{5}
$$
因为把各归一化的 $L_j$ 用相应指数上界后，所有显式倍率的乘积只剩首尾。每个步内的 $\lambda_j$ 也可以在 (5) 的左端再积分。式 (5) 使一个固定的有序块链有可用的矩，仍须给不同空间位置的选择数找到可相加的权。
