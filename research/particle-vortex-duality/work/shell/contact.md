# 贯穿簇的指数尾和三荷接合

**研究推导，待复核。** 在[真实贯穿簇](palm.md)上估计偶次矩时，保留整路换色中每一枚额外场腿的小因子。二次矩于是只需撤场磁单位与单臂的乘积，可以直接与[余图的三荷标记](../../../ising-to-o-n/work/xy-cft/arm/third.md)对接。

## 单个窗口

$T\ge1$，$f\ge0$，$F_A=\sum_{i\in A}f_i|Y_i|$。令
$$
          V=G(f,f),\qquad b=m_f/\sqrt T,
$$
其中 $G$ 是撤场后的单分量二点。对每个 $t\ge0$ 有
$$
   \boxed{\qquad
        \mathbb E_{uv}\sinh(tF_A)
             \le 4 e^{V t^2/2}\sinh(tb/\sqrt2).
   \qquad}                                                          \tag{1}
$$
此不等式也按奇数次幂的系数逐项成立。因而
$$
 \boxed{\qquad
             \mathbb E_{uv}F_A^2\le C b(\sqrt V+b).
 \qquad}                                                            \tag{2}
$$
若 $V>0,\ z\ge \max\{\sqrt V,4b\}$，则
$$
       \Pr_{uv}(F_A\ge z)
                \le C (bz/V)\exp[-c z^2/V].                         \tag{3}
$$

具体地，在[奇次磁矩](cluster.md#奇次磁矩)的证明中，固定 $p=1/(2T)$。若输入 $2k+1$ 枚 $Y_f$，保留各次实际配到场腿的因子 $\sqrt p$。对某个指定的配偶方式，先取普通互配和接场的各条路。普通互配每次至多为 $V$，因为可撤去对齐纵场，再按 Ginibre 恢复全部振幅。接场每次至多为 $m_f$，由 Ward 和对齐纵磁化的单调性。故换色后的 $(2k+1)$ 阶矩至多为均值 $\sqrt p\,m_f$、方差 $V$ 的一维高斯相应矩，其中普通互配对应高斯收缩。该上界对先作任意振幅削弱的图仍成立。用[不换色贯穿的吸收](palm.md#吸收)，每阶的共同代价为
$[pT(1-p)^T]^{-1}\le4$，这给 (1)。用一阶、三阶的系数及 Cauchy 即得 (2)。在 (1) 中取 $t=z/(2V)$，用 $\sinh x\le x e^x$ 于非负 $x$，得到 (3)。

沿[无界曲率纪录](../../../ising-to-o-n/work/xy-cft/charge/soft.md#一臂与软场)，取离两端固定比例的概率窗，$V\lesssim a_R^2$，$m_f\lesssim a_R T^\theta$，其中 $\theta<1/2$。则对所有固定 $j\ge1$，
$$
       \boxed{\qquad
          \mathbb E_{uv}(F_A/a_R)^j\le C_j T^{\theta-1/2}.
       \qquad}                                                      \tag{4}
$$
奇数阶直接用系数，其余阶在相邻阶插值。结论允许单臂磁化比撤场磁单位大，且没有对数损失。

## 两种真实配偶的比

按[三荷的两个精确式](../../../ising-to-o-n/work/xy-cft/arm/third.md#两个精确式)取任意预定的 $w_i\ge0$，设
$$
 \begin{aligned}
    L(w,f)&=\sum_i w_i A_i(f;u,v),\\
    D(w)&=\sum_{ij}w_iw_j[D_{ij}(u,v)+D_{ij}(v,u)].
 \end{aligned}
$$
其中 $A_i$ 在三荷与一荷之间指定一对互配，另两腿到 $u,v$。$D_{ij}$ 在两个三荷之间指定两对互配，另两腿到 $u,v$。则
$$
 \boxed{\quad
          L(w,f)^2\le C T D(w)\,b(\sqrt V+b) .
 \quad}                                                             \tag{5}
$$
证明先抽一条 $\mu_{uv,h}$ 真实横向路，余图按原场取横向 FK 簇。在该文 (4) 的记号中，$L_C$ 为余簇上的 $w_i T_i r'_i$ 质量，$F_C$ 为 $f_i r'_i$ 质量。由[给定路径后的补开](../../../ising-to-o-n/work/xy-cft/arm/attach.md#路径给定后的补开)，$L_C>0$ 的簇都接入所抽路径在原图中的簇 $A$，且 $r'_i\le r_i$。故
$$
      \sum_C L_C F_C
          \le\left(\sum_C L_C^2\right)^{1/2} F_A .
$$
在共同测度上作 Cauchy，左边积分为 $L(w,f)$，第一因子平方积分为 $D(w)$，第二因子平方积分为 $T\mathbb E_{uv} F_A^2$。用 (2) 即得。

沿上述纪录，$D(w)>0$ 时因此必须有
$$
              \frac{L(w,f)^2}{T D(w)a_R^2}\le C T^{\theta-1/2} .
$$
此处对所有非负 $w$ 同时成立。在同一纪录只需找到一张权表使左侧有一致正常数下界即可矛盾。即使只得下界 $T^{-\rho}$，任意 $\rho<1/2-\theta$ 也够。该下界仍须控制真实三荷配偶，不能把全部三荷二点矩的估计直接当作这个量。
