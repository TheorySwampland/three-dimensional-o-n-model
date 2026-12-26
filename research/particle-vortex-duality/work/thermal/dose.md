# 用两次实际改温的压强定义热单位

**条件推导，待复核。** 三维临界自由 XY，$\beta_c=\beta_\chi$，仅假设标准柱曲率一致有界。本页热压强不使用磁尺度。取 $0<D<2$，$h(1)=1$，$h(s)$ 为[单键能量的自由盒壳预测](collar.md#结论)，
$$
          p_R=\max_{1\le s\le R}(s/R)^D h(s),
                     \qquad T_R=R^3p_R .
$$
令 $C_k=Rk+\{0,\ldots,R-1\}^3$，$E_k=\sum_{e^-\in C_k}\cos\nabla_e\theta$。固定 $v=-2e_2$，两胞相距一胞宽。对 $0\le\tau\le\beta_c$ 置
$$
 \begin{aligned}
     F_R(\tau)
        &=\log\frac{\mathbb E_c e^{-\tau(E_0+E_v)}}
                          {(\mathbb E_c e^{-\tau E_0})^2},\\
     G_R(\tau)
        &=R^3[P_\infty(\beta_c-\tau,0)-P_\infty(\beta_c,0)]
                                     -\log\mathbb E_c e^{-\tau E_0}.
 \end{aligned}
$$
两个量都不含真空减除。$F_R$ 只用两次局部配分增量，$G_R$ 用全格与单胞的差。

## 三个等价的尺度检验

取 $L_R=F_R$ 或 $G_R$，每种选择分别成立
$$
 \begin{aligned}
      R^D h(R)\to0
        &\quad\Longleftrightarrow\quad
          L_R(uR^{D-3})\to0\quad\text{对某个固定 }u>0\\
        &\quad\Longleftrightarrow\quad
          L_R(uR^{D-3})\to0\quad\text{对每个固定 }u>0,\\
      \sup_R R^D h(R)<\infty
        &\quad\Longleftrightarrow\quad
          \lim_{u\downarrow0}\limsup_R L_R(uR^{D-3})=0 .
 \end{aligned}                                                      \tag{1}
$$
还可取一个固定小门槛 $\epsilon>0$，定义
$$
     d_R=\inf\{\tau\in[0,\beta_c]:L_R(\tau)\ge\epsilon\},
       \qquad h_{\rm dose}(R)=\frac1{R^3d_R}.
$$
空集时约定 $d_R=\infty$，$h_{\rm dose}(R)=0$，在 $R=1$ 另设 $h_{\rm dose}(1)=1$。则
$$
       \boxed{\qquad
          h_{\rm dose}(R)\lesssim p_R,\qquad
          \max_{1\le s\le R}(s/R)^D h_{\rm dose}(s)\asymp p_R .
          \qquad}                                                   \tag{2}
$$
对每个充分大的刷新纪录 $R^D h(R)=R^D p_R$，还直接有 $d_R\asymp1/T_R$。因此可以只用实参数局部配分，或用体压强与单胞压强，构造等价的热单位。门槛靠紧性确定，尚无数值。

## 证明

有 $0\le F_R(\tau)\le G_R(\tau)$，两者皆不减。对 $F_R$ 是不同胞的同号热增量混合导数非负。对 $G_R$，每胞按字典序逐个升温，前面已有的改动只会增加下一胞的对数增量。在此前的胞中只保留一个位移为 $v$ 的胞，就给 $F_R$ 下界。外边界误差先固定 $R$ 再送大盒消失。单调性也可直接从
$$
         G_R'(\tau)=
          \mathbb E_{\text{只改中心胞}} E_0
                        -3R^3\bar E_{\beta_c-\tau}\ge0
$$
得到，使用[齐次压强可微](../../../ising-to-o-n/work/continuity/order.md)和 Ginibre。

下面两条事实可对原包络成立，也可用任何满足[积分热对条件](block.md)的单位 $P_R$，相应 $T_R'=R^3P_R$。

* 若 $u_R\downarrow0$，则 $G_R(u_R/T_R')\to0$。按[真实增量截断 (3)](bulk.md#从真实热力学极限到局部增量)，先固定有限个邻胞，所有局部归一分母在剂量趋零时一致趋一，临界跨胞配对有界。再令邻胞数趋于无穷，截断费用为 $O(M^{-2\gamma})$。同一证明不要求 $u_R$ 单调。
* 若 $h(R)\ge c_* P_R$，则对每个固定 $u>0$ 在这些半径上
  $$
                   \liminf_R F_R(u/T_R')\ge c(c_*)\min(u^2,1)>0 .
                                                                    \tag{3}
  $$
  按[指定平行键 (2)](pin.md#结论)及分离核紧性，两胞归一交叉积分有严格正下界。局部热级数在原点有统一复盘，故在小 $u$ 上二阶项给下界。再用单调性。这一步对所有满足给定 $c_*$ 的大半径一致，若失败可从坏半径再选解析聚点。

对任意固定小门槛，第一条给 $d_R\gtrsim 1/T_R$。在纪录上取 $c_*=1,u=1$ 后按 (3) 选择门槛即可反向；若极大项发生在有限个小半径，由 $h_{\rm dose}(1)$ 兜底。这证 (2)。

若 $\sup_R R^D h(R)<\infty$，取 $P_R=R^{-D}$，第一条即得 (1) 的最后一个右端。若此上确界无穷，则沿刷新纪录 $R^D p_R\to\infty$，任一固定 $u>0$ 的剂量 $u R^{D-3}$ 在此列最终大于 $1/T_R$，由 (3) 有与 $u$ 无关的正下界。若只知 $\limsup R^D h(R)>0$ 且上确界有限，仍取 $P_R=R^{-D}$，在达到正比例的半径上直接用 (3)。因此有一个固定 $u$ 使整个极限为零就必有 $R^D h(R)\to0$。

最后若 $R^D h(R)\to0$，仍取 $P_R=R^{-D}$。在任意固定的分离位置，每个热标有 $o(1)$ 的归一壳预测，故所有含热标的分离核趋零，真空配对的分离核也趋零。[矩形截断](block.md#恢复任意剂量与磁窗)保证任一紧支归一热分母趋一，邻胞配对同样消失。再作第一条所用的两次极限，得每个固定 $u$ 的结论。

## 若一直没有热纪录

固定 $3/2<D<2$，若 $\sup_R R^D h(R)<\infty$，则临界比热和
$$
                     c_\infty=\sum_f C(e,f)
$$
有限，记号同[真温局部形变](repeat.md)。由[两侧能量 (1)](actual.md#当温热标)，在 $R\asymp |t|^{-1/(3-D)}$ 取 $P_R=R^{-D}$，再用 $|c_\infty-c_R|\lesssim R^{3-2D}$，得
$$
  \begin{aligned}
     \bar E_{\beta_c+t}
          &=\bar E+t c_\infty+O(|t|^{D/(3-D)}),\\
     P_\infty(\beta_c+t,0)
          &=P_\infty(\beta_c,0)+3\bar E\,t
                 +\tfrac32 c_\infty t^2+O(|t|^{3/(3-D)}).
  \end{aligned}                                                      \tag{4}
$$
若对每个 $D<2$ 都没有无界纪录，(4) 的压强余项对每个 $\eta>0$ 都是 $O_\eta(|t|^{3-\eta})$。未从这里推出三阶导数存在。

对于同一 $D$，真实轴向质量及正边界磁化还满足
$$
         m_{\rm ax}(\beta_c-t)\lesssim t^{1/(3-D)},\qquad
         M^+(\beta_c+t)\lesssim t^{\gamma_m/(3-D)}
                   \qquad(t\downarrow0).
$$
这里第二式另加磁尺度条件，$\gamma_m>1/2$ 可取[临界磁尺度上界](../../../ising-to-o-n/work/xy-cft/smoothing/scale.md)的幂。前者来自[不依赖磁尺度的升温质量上界](test.md#不需磁场的质量紧性)，后者来自[两侧一臂界](cold.md#磁上界)。若已知 $R^D h(R)\to0$，则第一式还可换成小 $o$，因为每个紧支热表的全阶流响应回到临界，再用[整空间截断](background.md)和[质量的唯一识别](rate.md#同一升温列的真实质量)即得。这些逆向限制提供检验纪录存在性的入口，未直接验证真实 XY 一定有无穷多纪录。
