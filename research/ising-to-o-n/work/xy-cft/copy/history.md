# 真实格长的散度序列只留三次中心

**条件推导，待复核。** 用[访问段上的截断](actual.md#一段访问上的光滑截断)和[提升一次平移](transport.md)。基场 $P$ 伸缩不动、$\mathcal K_P=\mathcal H_P$，$\mathcal E$ 为实对称维三层。$I=[l,r]$ 上的场一致趋于 $P$。记 $G(t)$ 为 $R=e^t$ 的实际外端模板。置
$$
       u_i(t)=-3 L_0^3 E[G(t)\mathcal V_{R;i}(0)],\qquad
       Y_t=\big(u(t),u(t-b),u(t-2b),\ldots\big).
$$
$I$ 以前可取零，$b=\log B$。这里 $\mathcal V_R$ 是[原格应力的散度](stress.md#网和原格模板)，与响应算子 $\mathcal V_P$ 区别。$u$ 只须有界可测，无须格距微分。

## 固定末端读数

将 $u_i$ 中的 $G$ 换成任一固定光滑外表 $Q$ 记作 $u_i^Q$。用[四次序列算子及外读数](transport.md#基点的归一与旋度)，有
$$
 \boxed{\begin{aligned}
   \|Y_t\|&\le C a(t),&
   u_i^Q(t)&=L_t^Q(Y_t)_i+O(a(t)^2),\\
   Y_{t+b}&=\mathscr A_{4,t}Y_t+O(a(t)^2),&
   \|\mathscr L_t Y_t\|&\le C a(t)^2 .
 \end{aligned}}                                                     \tag{1}
$$
所有论断在 $l\to\infty$、$h_I(t)\to\infty$ 的意义下一致，$\nu$ 充分小。$Q$ 可在所用光滑模板紧族取值。

首先 $\|u(t)\|\le C A_R$ 由给定外探针的自由壁上界。因 $a(t-kb)\le B^{\nu k}a(t)$，得到首式。对 $m=\lfloor N(t)/8\rfloor$，在半径 $B^{-m}R$ 到 $R$ 之间按[真实递推 (2)](memory.md#真迹的递推)逐层消元。内核在**每层**先放同一枚 $\mathcal V_R$，其支撑在最小壁内。由[两份原格模板 (3)](stress.md#逐尺度的自由壁界)，在从内起任一第 $-k$ 壁，
$$
   m_{\lfloor B^{-k}R\rfloor}
      \big(\mathcal V_R-B^{4k}\mathcal V_{B^{-k}R}\big)
                          \le C B^{4k}\zeta_R^\epsilon
                    \qquad(0\le k\le m).
$$
这里已略缩 $\epsilon$，同[相对尺寸 (3)](speed.md#相对尺寸上的两份预测)。故最内剩余项至多 $C B^{-(d_{\rm cut}-4-\nu)m}a(t)$，其余项可用对应格长的 $u(t-kb)$ 读出，代价 $O(\zeta_R^\epsilon)$。按已约定的幂次两份代价均为 $O(a^2)$。这给
$$
        u_i^Q(t)=\sum_{k=1}^m
           B^{4k} M_k^Q(t-kb) C(t-kb)^{-1} u_i(t-kb)+O(a^2).
$$
用[真实格长微分 (1)](actual.md#平滑模板与结论)改系数时刻为 $t$，误差至多 $C a^2 \sum k B^{-(L-4-2\nu)k}$。其余高次尾项同样可吸收，得到 (1) 首行。以 $t+b$ 为终点、$Q=G$，再把系数换到 $t$，得到递推。


为证明最后一项，先有任意固定 $m_0>0$ 的
$$
             u_i^{Q_j}(t)-u_j^{Q_i}(t)=O(\rho(t)^{m_0}),
             \qquad Q_j=\partial_j Q.                              \tag{2}
$$
取 $q=\rho(t)^{2m_0}$，在原点置半径 $q$、积分一的光滑概率窗，作向量势的一个分量，使用[无散 Ward (1)](ward.md#结论)的旋度版本。费用 $O(q^{-C}\zeta_R^\epsilon)$，因 $Q$ 远离原点。记 $Q(y)$ 为将 $Q$ 平移 $y$。对 $z\in\mathbb Z^3$，精确地
$$
    E[\mathcal V_{R;i}(z)Q(0)]
                   =E[\mathcal V_{R;i}(0)Q(-z/R)].
$$
右侧视为 $z/R$ 的光滑函数，原点附近任意固定阶导数为 $O(A_R)$，因导数只改外模板。故 Ward 中的格步和换成体积分仅付 $O(R^{-1}q^{-C})$。分部积分再以中心值替窗均值只付 $O(q)$。此即 (2)。结合首行读数，得 (1)。

## 四次补空间和真正的梯度

沿用 $\Pi_{4,t}$。如[全轴上消去两类谱 (2)](center.md#稳定和不稳定部分都只有二阶大小)，在基点选 $q_*<1$，使 $\mathscr A_{4,t}$ 在稳定部的正幂和在不稳定部的负幂均至多 $C q_*^k$。令 $\nu$ 足够小以使 $q_*e^{4\nu b}<1$。由[级数导数 (4)](actual.md#一段访问上的光滑截断)，$\|\partial_t\mathscr A_{4,t}\|\le C a(t)$。


固定 $t$，只取 $|k|\le m'=\lfloor h_I(t)/(2b)\rfloor$。在 $t+kb$ 使用 (1) 的递推，把算子换为 $\mathscr A_{4,t}$，余项至多
$$
                    C(1+|k|)e^{2\nu b|k|}a(t)^2 .
$$
向前或向后求和，两个截断端仅付 $C q_*^{m'}=O(\sigma(t)^2)$。于是
$$
                \|(1-\Pi_{4,t})Y_t\|\le C a(t)^2.
$$
由[有限旋度探针 (4)](transport.md#基点的归一与旋度)，取 $\mathcal W_t$ 的一份连续有界左逆 $J_t$，便得
$$
  \boxed{\quad Y_t=\mathcal W_t u_*(t)+O(a(t)^2),
      \qquad u_*(t)=J_t Y_t\in\mathcal E .\quad}                   \tag{3}
$$
例如在 $\mathcal W_t$ 的首项矩阵上用实 Gram 逆左乘转置，给 $\|\partial_t J_t\|=O(a(t))$。用 (1) 及[四次提升 (2)](transport.md#三次中心与右矩阵代入)，
$$
                u_*(t+b)=e^{-b D_*(t)}u_*(t)+O(a(t)^2).            \tag{4}
$$
式中提升的误差 $O(a)$ 已乘 $u_*(t)=O(a)$。这一步未用谱层单重或物理应力具有格上的标量迹。

## 局部连续速度

作补偿平均
$$
               v(t)=\frac1b\int_t^{t+b}
                        e^{(s-t)D_*(t)}u_*(s)\,ds .
$$
$v$ 局部绝对连续。记 $\mathcal C$ 为[三次层三点系数](center.md#结论)。


则
$$
 \boxed{\begin{aligned}
      &\|v(t)\|\le C a(t),\qquad
           v(t+s)=u_*(t)+o(a(t))\qquad(|s|\le C_0),\\
      &v'=-D_*v+O(a^2),\qquad
                  D_*'=-4\pi\mathcal C(v)+o(a),\\
      &\partial_t G_{e^t}(\mathbf x)
                   =\mathcal V_P(v(t))(\mathbf x)+o_{\mathbf x}(a).
 \end{aligned}}                                                     \tag{5}
$$
$D_*(t)=o(1)$；导数在几乎处处读取，$C_0$ 为任意固定数。最后一行对固定互离点表及其紧族成立，容许先按光滑窗积分。

事实上对任一时刻列取子列，按[散度峰 (2)](peak.md#结论)以 $a(t)$ 为除数，若基点的极限是 $P_i z$，则
$$
   \frac{u_i(t+s)}{a(t)}
           \longrightarrow -3 L_0^{-1}\mathbf g_P P_i z
                       =W_{i,P}(-3z)\qquad(|s|\le C_0+b).
$$
其中 $L_0^{-1}$ 来自四次态传至 $L_0$ 球面的权乘以 $L_0^3$。[基点梯度 (3)](transport.md#基点的归一与旋度)和左逆给 $u_*(t+s)/a(t)\to-3z$。故平均后仍是这个极限，得到首行及实际磁矩的导数式。按[实际谱坐标 (5)](actual.md#一段访问上的光滑截断)得到 $D_*'$ 一式。最后求平均的导数，移动端点由 (4) 抵消至 $O(a^2)$，指数中 $D_*'$ 的贡献亦同，剩下 $-D_*v$。这里没有微分 $u_*$。


## 包络可由速度及可和底项下控

有统一的
$$
                 a(t)\le C\big(\|v(t)\|+\sigma(t)\big).             \tag{6}
$$
若有反例列，则 $\sigma(t)+\|v(t)\|=o(a(t))$。取 $p$ 使
$$
     e^{-\nu|t-p|} A_{e^p}\ge H_\nu(t)/2 .
$$
$p$ 在段内且 $h_I(p)\to\infty$，否则与 $e^{-\nu h_I(t)}=o(a(t))$ 矛盾。又 $a(p)\le 3 A_{e^p}$。由[散度峰非零 (3)](peak.md#结论)，在 $p$ 用 $a(p)$ 作除数，取子列得 $v(p+s)/a(p)$ 在任意固定 $s$ 处趋于**同一非零**向量。若 $p$ 距 $t$ 趋于无穷，取 $s$ 指向 $t$，则
$$
     \|v(p+s)\|\le C a(p+s)
               \le C e^{\nu(|t-p|-|s|)}a(t)
               \le 3 C e^{-\nu |s|}a(p),
$$
让 $|s|$ 充分大即矛盾。因此可取 $t-p$ 有界，此时 $v(t)/a(p)$ 也趋于该非零向量，仍矛盾。

特别，在 $\mathcal E=0$ 时真实磁矩的总增量由 $\int\sigma$ 控制，删去两端固定大长度以后的全段增量可统一任意小。此处“底项”仅来自格上读数的精度及截段端点，与访问时长无关。
