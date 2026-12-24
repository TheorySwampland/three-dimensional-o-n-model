# 两侧各自作创新以后的镜像相关核

**研究推导，待复核。** 用[一张镜面的弱报告](../cascade/diagonal.md)的格盒 $I$ 和镜面 $\Pi$，两边都按 $I$ 编号。对三维最近邻球面模型，$N=3,4$ 分成各至多两维的两块，取偶周期磁化率端点 $\beta_*$。先在有限偶周期图上工作，再送热力学极限。下面的有限维结论只要求有界信号 $X=(q_i)_{i\in I},X'=(q_{\Theta i})_{i\in I}$ 满足

* 两侧给定一份共同资料后独立同分布。
* $(X,X')$ 在乘任意严格正逐坐标权以后有正关联。

前一项在全格上用[整面 Markov 性](../../ising-ii/plane.md#整层-markov-性)，后一项用[振幅格条件](../cascade/switch.md#两个相反方向的开关)。记
$$
             B_{ij}=\operatorname{Cov}(X_i,X'_j).
$$
因此 $B$ 半正定且逐项非负。每一侧的报告只减去**自己这一侧**的预测，不使用两侧一起给定的预测。

## 线性创新的全迹

令
$$
      dO_s=X\,ds+dW_s,\qquad dO'_s=X'\,ds+dW'_s,\qquad 0\le s\le u ,
$$
两份噪声相互独立且独立于原图，从零出发。写
$$
 \begin{aligned}
    p_s(y)&=\mathbb E\exp(y\cdot X-s|X|^2/2),\\
    m_s(y)&=\nabla\log p_s(y),\qquad C_s(y)=\nabla^2\log p_s(y),\\
    dZ_s&=dO_s-m_s(O_s)\,ds,\qquad
                   dZ'_s=dO'_s-m_s(O'_s)\,ds .
 \end{aligned}
$$
于是 $Z,Z'$ 各自是标准布朗运动。对 $\mathcal H=L^2([0,u];\mathbb R^I)$ 中的确定元素 $h$，用 $Z(h)=\int h_s\cdot dZ_s$。定义两侧的相关算子 $\mathcal Q$ 为
$$
        \mathbb E[Z(h) Z'(k)]=(h,\mathcal Q k)_{\mathcal H}.
$$
它半正定，算子范数至多一，且有连续积分核
$$
 \boxed{\begin{aligned}
     Q_{ij}(s,t)
        &=\mathbb E[(X_i-m_{s,i}(O_s))(X'_j-m_{t,j}(O'_t))],\\
     |Q_{ij}(s,t)|&\le B_{ij},\qquad
             \operatorname{Tr}\mathcal Q\le u\,\operatorname{tr}B .
 \end{aligned}}                                                     \tag{1}
$$
特别取 $u=t_0/Y,\ Y=R^3 b_R^2$，在[二荷纪录](../cascade/diagonal.md#充分条件)上若盒长至多 $s_0\le C_* R$，距平面至少 $d\ge1$，则
$$
      \operatorname{Tr}\mathcal Q
         \lesssim_{C_*} t_0 (s_0/R)^{3-2\rho}
                                     (1+s_0/d)^{2\rho}.             \tag{2}
$$
这里 $\rho<3/2$，只用 $B_{ii}\lesssim b_R^2(R/(d\wedge R))^{2\rho}$。这一迹是两份报告之间的全部线性创新相关，尚未包含较高次 Wiener 混沌。

为证 (1)，$m_s(O_s)$ 正是只读本侧报告至 $s$ 后的条件均值，故本侧创新是有标准二次变差的连续鞅。不同侧的真实噪声与另一侧全部变量独立，因此乘两份创新给上式的核。连续性由有限维有界信号及 $O_s$ 的连续性得到。半正定性由条件独立同分布，范数界用 Cauchy。给定共同资料 $\Pi$，置
$$
               r_i(s)=\mathbb E[X_i-m_{s,i}(O_s)\mid\Pi].
$$
则 $\mathcal Q=\mathbb E[r\otimes r]$ 且 $\mathbb E\|r\|_{\mathcal H}^2<\infty$，故其迹就是对角积分。

令 $M_i=m_{s,i}(O_s),\ M'_j=m_{t,j}(O'_t)$。有
$$
 \begin{aligned}
      0&\le \operatorname{Cov}(M_i,X'_j)\le B_{ij},\qquad
      0\le\operatorname{Cov}(X_i,M'_j)\le B_{ij},\\
      0&\le\operatorname{Cov}(M_i,M'_j)
                \le \min\{\operatorname{Cov}(M_i,X'_j),
                                      \operatorname{Cov}(X_i,M'_j)\}.
 \end{aligned}                                                       \tag{3}
$$
事实上 $C_s(y)$ 是只用本侧报告后的协方差，逐项非负，故 $m_s$ 递增。下界都由原图及独立噪声的正关联。第一行上界因给定 $O_s$ 后两侧信号仍正关联，用总协方差公式即得，另一侧同理。第二行上界也用该公式，例如给定 $O'_t$ 后，$X'_j$ 和 $M_i$ 的条件协方差非负，因为 $M_i$ 还只使用第一侧的独立噪声。四项展开后由 (3) 即得 (1)。这里不要求 $Q_{ij}(s,t)$ 在所有位置、时刻逐项非负。

## 确定权下的任意 Lipschitz 测试

给每侧一份实测试 $F(Z),G(Z')$，平方可积。设 $a,b$ 是 $\mathcal H$ 中的确定非负向量，且对所有连续路径 $z$ 和绝对连续位移 $\bar h_t=\int_0^t h_r\,dr$，
$$
       |F(z+\bar h)-F(z)|
                     \le\int_0^u a_s\cdot |h_s|\,ds ,
$$
另一份用 $b$。例如可用有限多个确定线性创新的 Lipschitz 函数，若用一般的确定 Wiener 积分，只需在积分存在且对绝对连续平移不变的满测集上满足该式。则
$$
    \boxed{\qquad
        |\operatorname{Cov}(F(Z),G(Z'))|
                 \le4\int_0^u\!\int_0^u a_s^{\mathsf T} B b_t\,ds\,dt .
             \qquad}                                                \tag{4}
$$
令
$$
       L_a(O)=\int_0^u a_s\cdot[dO_s+m_s(O_s)\,ds].
$$
给定本侧噪声，把 $X$ 逐坐标增大，$O$ 的速度差与 $m_s$ 的差均非负，故 $L_a\pm F$ 随 $X$ 不减。两侧先分别平均自己的噪声，再用信号正关联，得
$$
          |\operatorname{Cov}(F,G)|
                      \le \operatorname{Cov}(L_a,L'_b).
$$
具体可把两对相同符号或相反符号的协方差分别相加。右边去掉两侧的原始噪声，四项分别由 $B$ 与 (3) 控制。由此得 (4)。即使两组测试都来自非线性选取的输出，这里也必须对每个坐标有确定的灵敏度包络。

## 创新坐标下的对角积分

记 $\mathbb W$ 为本侧 Wiener 律。由积分方程
$$
               y_s(z)=z_s+\int_0^s m_t(y_t(z))\,dt
$$
从创新路径可恢复整份原报告。对每个固定有限图，$m_t$ 有界且一致 Lipschitz，方程有唯一连续解。记
$$
 \begin{aligned}
    g_u(v,w)&=\mathbb E\exp(v\cdot X+w\cdot X'
                                      -u(|X|^2+|X'|^2)/2),\\
    R(z,z')&=\frac{g_u(y_u(z),y_u(z'))}{p_u(y_u(z))p_u(y_u(z'))}.
 \end{aligned}
$$
两侧创新的联合律即 $R\,d\mathbb W\,d\mathbb W$，因为相对于两侧各自边缘的似然比只读两份终值，并且上述映射逐侧可逆。$R$ 逐点严格正且为半正定核，由给定 $\Pi$ 后两侧终值的似然比乘积再平均即可。特别 $R(z,z)\ge1$。用 $\sqrt u\,X+Z_{\rm std}$ 的位置报告，$u=t_0/Y>0$，其与 $O_u$ 相差一个确定的共同缩放。因此[弱报告的对角积分](../cascade/diagonal.md#充分条件)恰为
$$
                  M_I(t_0)=\int \sqrt{R(z,z)}\,d\mathbb W(z).       \tag{5}
$$

分别沿两侧的绝对连续平移方向求导，以 $D_s,D'_t$ 表对速度的导核。对 $s\le v\le u$ 定义
$$
    J_{s,s}=I,\qquad \partial_v J_{s,v}
                         =C_v(y_v(z))J_{s,v},
$$
另一侧同样记 $J'_{t,v}$。每个 $J$ 都逐项非负。对任意两条输入路径有
$$
   \boxed{\quad
       D_s D_t'{}^{\mathsf T}\log R
          =J_{s,u}^{\mathsf T}\operatorname{Cov}_{y_u(z),y_u(z')}
                                   (X,X')\,J'_{t,u}\ge0
                    \quad\text{逐项}.
          \quad}                                                    \tag{6}
$$
其中协方差用 $g_u$ 给出的倾斜律。对积分方程微分，得到 $D_s y_u=J_{s,u}$，逐项正性可用积分迭代。再用链式法则及逐坐标倾斜的正关联即可。式 (6) 是对数的跨侧导数，未声称创新路径的全部联合坐标满足格条件。
