# 真实角核在任意正交高斯报告中的上谱和早期信息

**研究推导，待复核。** 用[单位角的两份磁窗矩](fourth.md#二荷窗的全部正矩)、[角倍荷](../anisotropy/clock.md#角度的整数线性形式)及[实向量场的空轴比较](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)。三维最近邻，固定 $N\ge3$，$m_*(\beta)=0$，原零场充分大偶周期。$S$ 为任意 $n$ 个点。隐去平面 $T,Y$，其余投影向量记 $z$，$G$ 为给出 $z$ 后完整角图的单位点积。

## 逐表上谱

对任意确定非负权 $u$ 支于 $S$，写
$$
    V_j=\sum_{i,l}u_i u_l(1+|i-l|_\infty)^{-j},\qquad
                 B_j=\sum_{i,l}u_i u_l G_{il}^{(j)},
$$
$G^{(j)}$ 为单位角第 $j$ 阶相对谐波。则
$$
 \boxed{\quad
     \|\operatorname{diag}(\sqrt u) G\operatorname{diag}(\sqrt u)\|_{\rm op}
        \le B_1^{1/3} B_2^{1/6},\qquad
     \|B_1^{1/3} B_2^{1/6}\|_{p}
        \le C p^C V_1^{1/3} V_2^{1/6}
       \quad(p\ge1).
     \quad}                                                        \tag{1}
$$
首式由算子范数至多 HS 范数，及
$$
        \sum u_i u_l G_{il}^2
               \le (\sum u_i u_l G_{il})^{2/3}
                        (\sum u_i u_l G_{il}^4)^{1/3}
               \le B_1^{2/3} B_2^{1/3}.
$$
后式按[二荷窗的二正则图证明](fourth.md#二荷窗的全部正矩)，每份匹配的位置求和保留各标签点权 $u_i$。长度 $2k$ 的一圈改为
$\operatorname{tr}(\operatorname{diag}(\sqrt u)K\operatorname{diag}(\sqrt u))^{2k}\le V_2^k$，$K_{il}=(1+|i-l|_\infty)^{-1}$。一荷窗用[高斯行和](gaussianrow.md)。故得 (1)。等权时，$V_1\le C n^{5/3},\ V_2\le C n^{4/3}$，于是右侧为 $C p^C n^{7/9}$。

## 可预见的报告算子

只在 $S$ 上对 $z_i$ 做逐点线性高斯报告，速率矩阵 $L_i(t)$ 可以读过去，$0\preceq L_i(t)\preceq u_i I$。用标准布朗运动写
$$
         dA_i=L_i(t) z_i\,dt+L_i(t)^{1/2}dW_i,\qquad
                            0\le t\le t_0 .
$$
记录含有全部选择的随机数，后验相对原图乘
$\exp(\sum_i A_i\cdot z_i-\tfrac12 z_i^{\mathsf T}\int_0^t L_i(s)ds\,z_i)$
并归一。记 $\mathcal A_t$ 为当前资料，$E_t$ 为后验期望。对任意有界实标签 $F$，令 $v_t=\operatorname{Var}_t F$，$v_0>0$，$b=\|F-EF\|_\infty^2/v_0$。则
$$
 \boxed{\quad
   \operatorname{Var}(E[F\mid\mathcal A_{t_0}])
       \le C t_0 V_1^{1/3}V_2^{1/6}
                         \log^C(e+b)\ \operatorname{Var} F .
       \quad}                                                      \tag{2}
$$
$F$ 可读原来的全体自旋，包括两根隐轴。报告速率上界在开始时确定，实际使用的列向量和是否关闭均可选择。报告不可将两点变量线性混合后再取非局部精度。

确实预测鞅创新给
$$
        -\frac{d}{dt} E v_t
              \le E\sum_i u_i|\operatorname{Cov}_t(F,z_i)|^2 .
$$
由空轴比较，有
$\|\operatorname{Cov}_t(z_i,z_j)\|_{\rm op}\le E_t[T_iT_j]$，
而 $E_t[T_iT_j]$ 是原条件角图 $\tfrac12 r_i r_jG_{ij}$ 的后验平均。这是因为记录不读隐轴。加权上谱因此受 $E_t[B_1^{1/3} B_2^{1/6}]$ 控制。按 Cauchy 得
$$
          -\frac{d}{dt} E v_t
                     \le E\left[B_1^{1/3}B_2^{1/6}v_t\right].
$$
$E v_t\le v_0$ 且 $v_t\le b v_0$。用 (1) 及 Hölder，$p=\log(e+b)$ 即证 (2)。无须在每一份非零场后验上另证红外界。

例如 $u_i=1$，事件标签的质量在 $[e^{-D},1/2]$，则 (2) 的相对系数至多
$C t_0 n^{7/9}(1+D)^C$。这是关于原分布平均的结论。可与[逐点质量下界](reaction.md#有真实精度时的投影方差)分别使用，尚不能从这两式得到任意小幂的整表超额。
