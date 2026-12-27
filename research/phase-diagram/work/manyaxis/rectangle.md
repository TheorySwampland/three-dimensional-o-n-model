# 自适应投影式中的散度列可以用四点差完全消去

**研究推导，待复核。** 直接用[自适应平方公式](adaptive.md#用梯度长度作权)与[两个交叉配对的半正定性](../../../ising-to-o-n/work/continuity/cut.md#两个交叉配对)。本页先作单张隐图上的有限代数。隐图维数 $d\ge2$，任意非负耦合和单点半径，无外场。取不同坐标 $T,Y$，写 $K_{ij}=E T_i T_j$，$W_{ij|kl}=E T_i T_jY_k Y_l$，$Q=W-K\otimes K$。令 $a_i>0$ 任意，
$$
    P_{ij|kl}=a_i a_j a_k a_l W_{ij|kl},\qquad
    D_{ij|kl}=-a_i a_j a_k a_l Q_{ij|kl}.
$$
$D$ 不作整体半正定假定。取任意实对称阵 $A$、任意实列 $g$，记
$$
  H_{ij}=A_{ij}/(a_i a_j),\quad h_i=g_i/a_i,\quad B=A+g a^{\mathsf T},
  \qquad
  \square H_{ij|kl}=H_{ik}+H_{jl}-H_{il}-H_{jk}.
$$

## 恒等式

令 $V_i^{jl}=h_i+H_{ij}+H_{il}-H_{jl}$。有
$$
 \boxed{\begin{aligned}
     -Q(B,B)+\frac14\sum_{ijkl}D_{ij|kl}(\square H_{ij|kl})^2
                 &=\sum_{jl}\sum_{ik} D_{ij|kl}V_i^{jl}V_k^{jl}
                    \ \ge0 .
 \end{aligned}}                                                     \tag{1}
$$
证明在右侧把两个因子分别写成
$(h_i+H_{ij})+(H_{il}-H_{jl})$ 和
$(h_k+H_{kl})+(H_{kj}-H_{lj})$。第一项相乘给 $-Q(B,B)$，每个一次交叉项在 $i,j$ 或 $k,l$ 互换下抵消。最后一个乘积为
$(H_{il}-H_{jl})(H_{kj}-H_{lj})$，把每对下标内部独立交换取平均恰是四点差平方的四分之一。固定 $j,l$ 后对 $i,k$ 求和非负，因 $D_{ij|kl}$ 对这两个下标的对称部半正定，即上述两个交叉配对不等式。

这给出一个不需要对带号散度 $g$ 作估计的上界。记
$$
     C=\operatorname{diag}(a)K\operatorname{diag}(a),\qquad
     L=\operatorname{diag}(C\mathbf1)-C.
$$
逐项有 $D_{ij|kl}\le C_{ij} C_{kl}$，因 $P\ge0$。所以
$$
 \boxed{\quad
          Q(B,B)\le\|L^{1/2}H L^{1/2}\|_{\rm HS}^2
                \le \sum_{ij}(C\mathbf1)_i(C\mathbf1)_j H_{ij}^2 .
       \quad}                                                       \tag{2}
$$
第一式用 $L=\tfrac12\sum C_{ij}(e_i-e_j)(e_i-e_j)^{\mathsf T}$，第二式用 $C\succeq0$ 和二重张量积的序。尤其 $H_{ij}=u_i+u_j$ 时对任意 $g$ 有 $Q(B,B)\le0$，且 (2) 右边的最后一式允许先从 $H$ 减去任意这种阵。

## 在实际投影中计入其余正项

取[梯度长度作权](adaptive.md#用梯度长度作权)的设置，$a_i=(\epsilon^2+|\nabla_i\psi|^2)^{1/2}$，$w_i=\nabla_i\psi/a_i$，$A_{ij}=w_j^{\mathsf T}(\partial_i\nabla_j\psi)w_i$。则该文式 (3) 中的后两项给出
$$
 \begin{aligned}
    W^\times(A,A)-Q(B,B)
       &\ge W^\times(A,A)+\tfrac14\sum_{ijkl}P_{ij|kl}(\square H_{ij|kl})^2
                        -\|L^{1/2}HL^{1/2}\|_{\rm HS}^2,
 \end{aligned}                                                      \tag{3}
$$
其中 $W^\times(A,A)=E(T^{\mathsf T}A Y)^2$，这里取单张隐图平均。若 $L^{1/2}HL^{1/2}$ 在原律的平均平方可用 $W^\times$、$P$ 的四点差及已有正项上盖，就不再需要单独处理 $g$ 或其交叉项。取 $\epsilon\downarrow0$ 时仍需该文的非线性像逼近或合适的变分版本。

还有一个结构可逐表使用。取一般的光滑正凸函数 $a_i=a_i(p_i)$，其中 $p_i=\nabla_i\psi$ 是可见坐标中的向量，取 $w_i=\nabla a_i(p_i)$，$A$ 和 $B$ 同上。若
$$
              \nabla^2 a_i(p_i)\succeq
                     \gamma_i w_i w_i^{\mathsf T}/a_i,\qquad
                         \gamma_i\ge0 ,
$$
则在[自适应平方公式 (1)](adaptive.md#变权的平方式)中，Hessian 三项与 $-Q(B,B)$ 的总和至少为
$$
 \begin{aligned}
       &\sum P_{ij|kl}\left[
         \gamma_i\gamma_k H_{ik}^2+2\gamma_k H_{ki}H_{kj}
                                            + H_{il}H_{kj}\right]-Q(B,B).
 \end{aligned}                                                      \tag{4}
$$
确实 $\partial_i w_k=(\nabla^2 a_k)(\partial_i p_k)$。第一项用迹中的两个半正定矩阵下界。第二项固定 $k,l$，利用 $W_{ij|kl}$ 作为 $i,j$ 的矩阵半正定，再把 $\nabla^2 a_k$ 换成其下界。第三项即 $W^\times$。这里的 $H$ 是按 $a_i a_j$ 除过的双线性型。

例如取 $\gamma_i=1$，即允许 $a_i$ 对数凸，(4) 第一部分恰是
$\tfrac14\sum P_{ij|kl}(H_{ik}+H_{il}+H_{jk}+H_{jl})^2$。
把 (1) 的 $P$ 四点差计入后，得到更短的下界
$$
 \boxed{\quad
       2\sum_{ik}a_i a_k M_{ik} H_{ik}^2
              +2W^\times(A,A)-\|L^{1/2}HL^{1/2}\|_{\rm HS}^2 ,
       \quad}                                                       \tag{5}
$$
其中 $M_{ik}=\sum_{jl}W_{ij|kl}a_j a_l$。所以若 $M_{ik}\ge (Ka)_i(Ka)_k/2$ 在 $H_{ik}\ne0$ 处成立，(5) 非负。这里只把它作为充分条件。对一般图，现有[四腿的对角下界](reaction.md#只看一次角图)还不能给这个比例。
