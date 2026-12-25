# 真纵坐标全部给出后的两端小偏角

**研究推导，待复核。** 沿[大曲率端标](../charge/report.md)的标准柱、非零全格距极限和无界纪录 $T=T_R\to\infty$，这里只有[正场一臂改进](../charge/soft.md)需要全格距输入。允许 $\Delta=3/4$。下面先给出**全柱每个真纵坐标**，再对横向场作可适应的带噪观测。整批报告的空间分辨率可以随 $T$ 以正幂增长。结论不把给定真纵坐标后的全部逐点高斯报告包括在内。

## 报告

记 $s_i=(X_i,Y_i)$，此处 $Y_i$ 是横向自旋坐标。以 $X_R^{\rm sum}$ 表[一臂改进](../charge/soft.md)中的 $X_R$，即自由格点磁化率盒和。仍用 $a_R^2$ 表单分量的轴向二点，$X_R^{\rm sum}\asymp R^3 a_R^2$。两端分别钉在角 $A\alpha,B\alpha$，$A,B=\pm1$，与内部自旋一起归一。取
$$
  \alpha=T^{-1/2+\rho},\qquad
  0<\rho<\delta/2,\qquad e=\delta/2-\rho>0,\qquad
  \varepsilon=T^{-e}.
$$
中段 $D$ 到两端的距离至少为 $c_0R$。固定 $1\le l\le R$，以边长 $l$ 的格点小立方体将 $D$ 切成至多 $C(R/l)^3$ 片 $Q$，允许片的边缘截断。

报告表 $\mathcal H$ 先读取整个 $X$。随后每步可依据 $X$ 和此前读数 $b$ 选择
$$
                  Z_j=f_j(X,Y_D;b)+N_j ,
$$
$N_j$ 是独立标准高斯向量。允许报告维数和步数随 $R$ 增长，先取有限表。设存在对每个相同历史成立的控制
$$
 |f_j(X,y;b)-f_j(X,y';b)|
             \le\sum_Q c_{jQ}(X,b)\sum_{i\in Q}|y_i-y'_i|,
 \qquad c_{jQ}\ge0.
$$
要求在任一完整历史上，这些系数形成的矩阵满足
$$
     \sum_j\left(\sum_Q c_{jQ} z_Q\right)^2
         \le\frac{t}{X_R^{\rm sum} l^3}\sum_Q z_Q^2
                    \qquad(z_Q\ge0).                              \tag{1}
$$
例如每片读一个 $\sqrt{t/(X_R^{\rm sum} l^3)}\sum_{i\in Q} f_i(X,b)Y_i$，其中 $|f_i|\le1$，允许片内逐格点变号，还可根据前面小片的结果改写掩膜。把探测次数加倍、每次振幅除以 $\sqrt2$ 也可。报告只用 $X$ 时不花费 (1) 的预算。

## 结论

以 $P_+,P_-$ 表 $A=B=+1$、$A=B=-1$ 时整表 $\mathcal H$ 的分布。写 $u_l=a_l/a_R$，则两个方向的相对熵均满足
$$
 \boxed{\quad
   \max\{D(P_+\Vert P_-),D(P_-\Vert P_+)\}
       \le C t\,\varepsilon u_l
                    \sqrt{\log(2+u_l/\varepsilon)} .
 \quad}                                                            \tag{2}
$$
取 $l=\max(1,\lfloor R/T^\eta\rfloor)$、$0\le t\le T^\gamma$，$\eta,\gamma\ge0$ 且
$$
                     \gamma+\eta\Delta < e ,
$$
则存在 $\kappa>0$ 使
$$
 \mathbb E\left\|\mathcal L(A,B\mid\mathcal H)
                 -\tfrac12(\delta_{++}+\delta_{--})\right\|_{\rm TV}
        \le C T^{-\kappa},\qquad
  \mathbb E\operatorname{Cov}(A,B\mid\mathcal H)\ge1-C T^{-\kappa}.    \tag{3}
$$
还有每个 $Q$ 上的同一耦合，将两同号端标试验的横坐标逐点排成有序，满足下述 (5)。特别地，精确纵坐标已给出后，小片内部可能依振幅起伏的响应仍有一个同时的上界。

## 符号耦合

两个同号端标模型由 $Y\to-Y$ 互相变到，$X$ 的边缘相同。按此边缘只抽一次全部 $X$。给定它，记 $r_i=(1-X_i^2)^{1/2}$，则 $Y_i=r_i\sigma_i$。两份符号图都为耦合 $J_{ij}r_ir_j$ 的铁磁 Ising，两个端面带来的实场分别是 $\pm\sin\alpha\,(u_i+v_i)r_i$。由单调耦合可在同一 $X$ 上取
$$
                 Y_i^+\ge Y_i^- \quad\text{对所有 } i.
$$
可测性例如由两份热浴用共同随机数取极限得到。写 $M_Q=\sum_{i\in Q}(Y_i^+-Y_i^-)$。设两端均为零角时的纵向磁化为 $m_i$，由整体旋转和[正场上界](../charge/soft.md#一臂与软场)在中段有
$$
     0\le\mathbb E M_Q=2\sin\alpha\sum_{i\in Q}m_i
                  \le C\varepsilon l^3 a_R .                      \tag{4}
$$
这里用了 $T$ 的纪录性，在中段每点周围取半径为 $cR$ 的盒，补齐并将盒外钉为正纵轴，只会增大 $m_i$。

令 $v_l=l^3 a_l$。两个边缘中 $\sum_Q Y_i^\pm$ 各自中心化后的次高斯参数至多为 $C v_l$，这里 $\sum_Q$ 表对该片内格点求和。确实旋回零角后是同一非负权的纵横组合。由[中心化压强界 (1)](../../walsh/finite/pencil.md#结论)，其方差代理由零角时横向核在该片上的总和控制。撤去非负纵向场、把子图放入全格自由态给上界 $C l^3 X_l^{\rm sum}\le C v_l^2$。故不论耦合如何，$M_Q-\mathbb E M_Q$ 有同阶次高斯尾。由 $M_Q\ge0$，在 $C v_l\sqrt{\log(2+u_l/\varepsilon)}$ 截断，以下部分用截点乘 (4)，余尾用次高斯积分，得
$$
    \boxed{\quad
       \mathbb E M_Q^2
         \le C\varepsilon l^6 a_l a_R
                         \sqrt{\log(2+u_l/\varepsilon)} .
    \quad}                                                         \tag{5}
$$
所用 $u_l$ 有一致正下界，由轴向单调性或正则变化和固定倍可比即可。

## 逐次读取

在两次实验中都先保留耦合得到的 $(X,Y^+,Y^-)$，其分布完全相同。只有生成报告时一个使用 $Y^+$，另一个使用 $Y^-$。给定同一历史，两步高斯核间相对熵为两次信号差的平方的一半。按链式法则、单调耦合及 (1)，任一方向的联合相对熵至多为
$$
  \tfrac12\mathbb E\sum_j\left(\sum_Q c_{jQ}M_Q\right)^2
      \le \frac{t}{2X_R^{\rm sum}l^3}\sum_Q\mathbb E M_Q^2 .
$$
用 (5) 和小片总数，再遗忘横向真值即得 (2)。计数无限的报告可按有限前缀取极限，但 (1) 需对各前缀一致。

由正则变化，对任意 $b>\Delta$ 有 $u_l\le C_b(R/l)^b$。严格指数条件下可选 $\gamma+b\eta<e$，故 (2) 右侧按逆幂趋零。用 Pinsker 不等式，及[两端相反时的配分比](../charge/report.md#两个端标)至多为 $\exp(-cT^{2\rho})$，得 (3)。整个推导不要求二点函数局部平方可积。

若 $l=1$，(2) 右侧含 $a_R^{-1}$。因此从任意负幂尺度的粗横向报告推进到逐点独立的横向报告，还须处理对位置敏感的符号预测。这里没有将粗观测的结论当成给出整套振幅后仍可保留所有精细读数。
