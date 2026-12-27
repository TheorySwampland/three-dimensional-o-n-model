# 用一枚低层远端和磁点词检测所有三次激发

**原格研究推导，待复核。** 取临界自由 XY 的任一伸缩不动磁聚点 $P$，用[真实低层磁图](lowgraph.md)和[整份速度](stress.md)。记
$$
      S=S_{\rm act}\oplus S_{\rm hi},\qquad
          S_{\rm act}=S_{\rm mag}\oplus S_{\rm bot}.
$$
$S$ 是实对称三次层，$S_{\rm bot}$ 是所有非磁底能三的正底轨道线，$S_{\rm hi}$ 是其余**非磁三次激发**，每枚只来自底能严格小于三的非磁荷。记 $P_{\rm act},P_{\rm hi}$ 为相应投影。本页不使用三次正底场的保正性检验。将三次激发送到同一荷的更低层，能在原格上以高度增长的严格差排除这种独立速度。

## 结论

在同一份原格实段的深处，有一份实矩阵 $E_t:S_{\rm act}\to S_{\rm hi}$ 及固定表参数间距上的全纯矩阵 $\mathfrak E$，使
$$
 \boxed{\begin{aligned}
       P_{\rm hi}v&=E_t P_{\rm act}v+O(e^{-\lambda_1 M}),\\
       \|E_t\|&\le C(\Delta(t)+e^{-\lambda_1 M}),\\
       E_t&=\mathfrak E(Z_t^0)+O(a(t)),\qquad \mathfrak E(\Pi Z)=0 .
 \end{aligned}}                                                       \tag{1}
$$
这里 $\Delta(t)$ 是[同一格场偏移表的非中性距离](offset.md#结论)，不是磁维数；$\Pi$ 为积荷中性投影。$\lambda_1>0$ 仍可在预先选定的几何及图表间距以后、最终选 $\nu$ 以前固定。在 $P$ 的充分小固定邻域内成立。因此
$$
 \boxed{\quad
      |P_{\rm hi}v|\le C(a\Delta+e^{-\lambda_1 M}),\qquad
       v=(1+\mathfrak E(Z_t^0))P_{\rm act}v+O(a^2).
        \quad}                                                        \tag{2}
$$
这里 $1$ 在 $S_{\rm act}$ 上是自然嵌入。真实条件比 $\|P_{\rm hi}v\|=o(a)$ 多给一份可微读法，且第一式没有独立的纯二次误差。此处的检测用**局部梯度腿和低层外行**，未将一份全空间积分 $J^\circ$ 断为对所有激发单射。

## 有限个一阶探针

取单个磁点词 $F_t$，标号为 $W_\Delta$ 的两个颜色，位置互离。预留一只与这些点互离的开小球，均位于当前 $R=e^t$ 单位的 $1/16$ 小盒内，保留各自正距。给定实光滑权 $\psi$ 紧支在所留球内，一枚方向 $i$，置
$$
     X_t(f)=
        F_t\int\psi(z)\,\tau^*_{Rz}\partial_i^{[R]} W_3(t) f\,d^3z ,
           \qquad f\in S .
$$
标号和位置几何都是固定的，$\partial_i^{[R]}$ 是原格中心差分乘 $R$。记 $P_{\rm m},P_{\rm x}$ 为[全低带](lowgraph.md) $L$ 上的磁及非磁投影。取检测行
$$
                J_t f=(P_{\rm x}-A_tP_{\rm m})\ell_t X_t(f).
                                                                    \tag{3}
$$
这份 $J_t$ 与球孔积分 $J_F$ 分开。它只涉及分离点数据。确实在积分中中心差分可准确转给 $\psi$，由原格插值与整步平移对易，所得权为
$$
                -\frac R2\big(\psi(z+e_i/R)-\psi(z-e_i/R)\big)
                    =-\partial_i\psi(z)+O(R^{-2}).
$$
$W_3$ 的标号半径可直接取一，因为所有固定紧集可在最终选 $\gamma$ 时共同放入图中；如有需要也可取固定小半径并按[单位换算](network.md#标记与单位换算)恢复。

在 $Z_P$ 上，(3) 是把 $[\partial_i\phi_f(z)\,F]$ 先对 $z$ 积分，再取全部 $L_{\rm x}$ 的径向坐标。任意 $\chi$ 中的中心分量只能送到同一荷。因此它在 $S_{\rm act}$ 上为零。所有 (3) 在 $S_{\rm hi}$ 上则**联合单射**。确实取非零 $f\in S_{\rm hi}$，选一枚有非零分量的 $\chi$，则 $d_\chi<3$。有方向 $i$ 使 $Q_\chi P_i f\ne0$，由升算子 $\sum_i K_i P_i\ge6D$。对有限能量本征向量 $P_i f$ 用[一枚点配磁词到达整份荷 (1)](../pairball/reach.md#结论)，存在一张磁点词使中心为零时，该球内簇在荷 $\chi$ 的底层分量非零。位置可在预定开小球内且互离，因所引结论允许开区限制。底层在 $L_{\rm x}$ 中。球心的 $\partial_i\phi_f$ 正是 $P_i f$ 的点场，由[点态与平移](../copy/covariant.md#逐点缩小和后裔)。取零附近足够窄的固定窗保持投影非零。涉及复系数时只须拆为实线性组合。有限维下可一次选出有限批 (3)，下文用 $J_t$ 表它们的叠置。

由[远壁的全纯读数 (6)](terminal.md#带投影的全纯读数)和[磁图 (2)](lowgraph.md#结论)，有
$$
 \begin{aligned}
          J_t&=\mathfrak J(Z_t^0)+O(a(t)),\\
     \mathfrak J(\Pi Z)P_{\rm act}&=0,\qquad
            \|J_t P_{\rm act}\|\le C(\Delta(t)+e^{-c M}).
 \end{aligned}                                                       \tag{4}
$$
第二行的中性式在独立复表上也成立。确实每个 $\ell$ 展开中的模板缩并都是同一荷的配对，外行用时间反射左槽。中性表里一枚来自三次正底轨道的点不可能由磁点送到 $L$ 的任何槽；一枚磁点只送往 $L_{\rm m}$。真实上盖按[磁图的单次投影](lowgraph.md#选取有界的磁列)相同证明，先在各自真实时刻去掉非中性部分，增长乘积只付一次权。格差的窗误差也在指数尾内。故 $J_t|_{S_{\rm hi}}$ 在小邻域有一致有界左逆，$\mathfrak J(Z)|_{S_{\rm hi}}$ 在基点小复球亦然。

## 真实散度的低层读数

在 (3) 的每一项中，把 $F_t$ 的各点先换成本点的固定小壁预测，得到 $\widehat F_t$，上确界共同有界。全部小壁与 $\psi$ 的支撑正离，在 (3) 中这样读不改数值。取相对网距 $e^{-\eta M}$ 的粗化实际散度 $\widetilde{\mathcal V}$，置
$$
                 Y_t=\widehat F_t\int\psi(z)
                                \tau^*_{Rz}\widetilde{\mathcal V}_i\,d^3z .
$$
按[粗化散度 (4)](height.md#每个峰使用的高度)及[固定阶自由矩](../copy/stress.md#格差与单镜的基本估计)，有
$$
          b_R(Y_t)\le C e^{5\eta M}.
$$
这里 $b_R$ 用所有较大自由盒，所引局部格差矩上盖在这些盒中一致，见[真实高度的计算](truncate.md#把一次额外误差传到末端)。$\eta$ 小且 $M$ 足够大时，粗网读数的支撑仍留在 $\psi$ 所在球的固定小邻域内。按[网距的自由壁差 (3)](../copy/stress.md#逐尺度的自由壁界)及[真实梯度 (1)](stress.md#结论)，先在积分点自身固定小壁比较，再乘回与之正离的 $\widehat F_t$，有
$$
               m_R\big(Y_t+\tfrac13 X_t(v)\big)
                     \le C(e^{-c_0\eta M}+\omega).
$$
所有比较只在零场自由壁进行。乘回 $\widehat F_t$ 时可用固定比例切盒；给定外部只需该插入的壁预测，无须 $\partial_i W_3(t)v$ 的任何高度上盖。

令 $5\eta<\lambda_0/2$，$\lambda_0$ 是[有限高度低层式 (1)](lowgraph.md#结论)的指数。该式作用于 $Y_t$，用远壁行对 $m_R$ 的有界性，给
$$
                          |J_t v|\le C e^{-\lambda_1 M}
$$
对某个统一 $\lambda_1>0$。设 $J_{\rm hi},J_{\rm act}$ 为 $J_t$ 在两部分的限制，取
$$
        E_t= -(J_{\rm hi}^{\mathsf T}J_{\rm hi})^{-1}
                          J_{\rm hi}^{\mathsf T} J_{\rm act}.
$$
$\mathfrak E$ 用 $\mathfrak J(Z)$ 代替 $J_t$，转置仍为实基下的复线性运算。相应逆矩阵在基点可逆，(4) 给 (1) 的全部估计，进而得 (2)。$S_{\rm hi}=0$ 时取空行即可。

上述使用正底层可达性只为证明 (3) 的零阶低带行满秩。全程没有用低底能荷的三次激发自身为正，也没有把磁测试的有限部响应当成逐点响应。
