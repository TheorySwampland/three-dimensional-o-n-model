# 连续薄化中两份单圈协方差之差与自适应测试

**研究推导，待复核。** 用[连续薄化](flow.md)。起始参数 $\alpha=N/2>2$，$0<t<\alpha-2$，$a=\alpha-t$。剩余时长 $r$ 的边缘密度为
$$
          \pi_t(r)=Z_a(r)Z_t(\mathbf1-r)/Z_\alpha(\mathbf1).
$$
以下 $y,z$ 记单圈占用向量，积分的底测度为 $\Lambda$ 在占用向量上的像。$Z_b$ 在正方盒外延拓为零，只在内部取分母。记
$$
 k_-(r,y)=\frac{Z_a(r-y)}{Z_a(r)},\qquad
 k_+(r,y)=\frac{Z_t(\mathbf1-r-y)}{Z_t(\mathbf1-r)} .
$$
设 $p_\pm(y)=F(r\pm y)-F(r)$，$L_\pm F=\int k_\pm(r,y)p_\pm(y)\,d\Lambda(y)$，$L=L_-+L_+$。$F$ 可为闭方盒上的光滑实函数。所有含 $\pi_t$ 的积分记 $E$。定义
$$
 \begin{aligned}
 D&=E\int k_-(r,y)p_-(y)^2\,d\Lambda(y),\\
 Q&=E\iint k_-(r,y+z)
             [F(r-y-z)-F(r-y)-F(r-z)+F(r)]^2\,d\Lambda(y)d\Lambda(z),\\
 P_\pm&= E\iint [k_\pm(r,y+z)-k_\pm(r,y)k_\pm(r,z)]
                         p_\pm(y)p_\pm(z)\,d\Lambda(y)d\Lambda(z).
 \end{aligned}
$$
$P_-$ 正是对**随总时长变化**的测试 $p_-$ 取[两枚不同圈的协方差](palm.md#指定一圈的核)，并将强度参数 $a$ 的平方除去。$P_+$ 同样用 $t$ 作参数。

## 两种方向的平方式

有
$$
 \boxed{\qquad -E[F LF]=D,\quad
                 E(LF)^2=Q-P_--P_+,\qquad
                P_-\ge-D/a,\quad P_+\ge-D/t .
          \qquad}                                                   \tag{1}
$$
事实上 $\pi_t(r) k_-(r,y)=\pi_t(r-y)k_+(r-y,y)$，故 $D$ 也等于把负号换成正号的积分，$Q$ 同理。首式由换元。两个下界由单圈线性统计的实际方差非负。这里只用 $t>0$，单圈核的有界性无需延伸到该参数，因为测试增量至多是占用总量的固定倍，实际圈总量确定。

对混合项用 $r\mapsto r-y$，记
$q=F(r+y+z)-F(r+y)-F(r+z)+F(r)$。则
$$
  E[L_-F\,L_+F]
      =-E\iint k_+(r,y+z)\,p_+(y)(p_+(z)+q)\,d\Lambda(y)d\Lambda(z).
$$
同时 $P_-$ 在 $k_-(r,y+z)$ 下的部分换元后积分的是 $(p_+(y)+q)(p_+(z)+q)$。将 $P_+,P_-$ 加到 $E(LF)^2$ 上，单独的 $L_\pm$ 平方消去，剩下的交叉项由 $y,z$ 对称性使得只余 $q^2$。这就给出 (1)。所有式子亦可先把两枚圈同时限制到占用总量大于 $\epsilon$，再由总时长的约束送零。

## 条件期望沿薄化时间的曲率

取[保留最后一个单位参数](flow.md#保留最后一个单位参数)的 $F=F_a$，起始测试 $f$ 光滑。记 $U(t)=\operatorname{Var}_{\pi_t} F_a$，由[鞅耗散](flow.md#鞅的精确耗散)有 $U'=D$。进一步
$$
 \boxed{\qquad
     U''= Q-2P_-= E(LF)^2+P_+-P_- .
        \qquad}                                                     \tag{2}
$$

为核对第一式，令 $\mathcal A=\partial_t+L_-$。沿已经揭露的圈形成的递减剩余时间过程，$F_a$ 是鞅，故 $\mathcal A F_a=0$。固定 $y$ 时 $k_-(r,y)$ 也是鞅读数，因为时长再减少 $h$ 时，有
$$
 E\!\left[\frac{Z_{a-h}(r'-y)}{Z_{a-h}(r')}\ \middle|\ r\right]
       =\int \frac{Z_h(r-r')Z_{a-h}(r'-y)}{Z_a(r)}\,dr'=k_-(r,y).
$$
因此对 $p_y=p_-(y)$，$q_{yz}=p_y(r-z)-p_y(r)$，在 $k_-(r,y)>0$ 时有
$$
      \mathcal A p_y
          =-\int [k_-(r-y,z)-k_-(r,z)](p_z+q_{yz})\,d\Lambda(z).
$$
在 $\mathcal A(k_-(r,y)p_y^2)$ 的跳跃乘法公式中，打到 $k_-$ 的单项为零，混合增量产生
$$
  \int [k_-(r,y+z)-k_-(r,y)k_-(r,z)]
                               (2p_y q_{yz}+q_{yz}^2)\,d\Lambda(z).
$$
前项抵消 $2k_-p_y\mathcal A p_y$ 中带 $q_{yz}$ 的部分，后项把平方的系数改为 $k_-(r,y+z)$，剩下的正是 $-2P_-$。在 $0<t<\alpha-2$ 的紧子段内，(2) 型的[条件积分](flow.md#保留最后一个单位参数)改用 $x_i=r_i v_i$ 后，$F_a$ 有固定有限图上一致的各阶空间导数和一阶参数导数。$k_-$ 分母在内部严格正，分子延拓过零时一阶连续，$a>2$。可先固定 $y$ 在总量大于某门槛的部分，对 $r$ 离边界的轨迹作分部，再取极限。合并后的项由 $|p_y|\le C\sum y_i$，$|q_{yz}|\le C(\sum y_i)(\sum z_i)$ 及单圈、双圈总时长有限一致控制。特别，积分式对紧时间段成立，给出几乎处处的 (2)。

## 一项足够的沿程估计

当 $U,D>0$ 时，由 (1) 和 Cauchy，
$$
    \frac d{dt}\log\frac{D}{U}
                \ge \frac{P_+-P_-}{D}
                \ge -\frac1t-\frac{P_-}{D}.                       \tag{3}
$$
因而只须控制实际测试的一个加权平均。具体令 $T=\alpha-2$，若
$$
           \int_0^T (P_-/D)_+\,dt\le H ,
$$
则在 $D(0)>0$ 的情形有
$$
         \boxed{\qquad
            U(T)
              \le \frac{1}{1-2^{-\exp(-H)}}
                              [U(T)-U(T/2)] .
                \qquad}                                           \tag{4}
$$
确实 $D(0)$ 取起始 $r=\mathbf1$ 的同一积分，若 $D(0)>0$，则 $t D(t)/U(t)\to1$。由 (3) 可逐次延到 $T$，并得 $D(t)/U(t)\ge e^{-H}/t$，故 $U(T/2)\le 2^{-\exp(-H)} U(T)$。(4) 比较的是两个正时间的读数。要将 $U(T)$ 与 $\operatorname{Var} f$ 比较，可直接用一次[线性统计足够](flow.md#一条线性统计足够)的 Cauchy。此处 $b=p_-$，故
$$
      D^2\le(\operatorname{Var} f-U)
               \left( P_- +D/(a-1)\right).
$$
对 $D>0$ 除以 $D$ 并沿时间积分，得到应使用的结论
$$
        \boxed{\qquad
           \operatorname{Var} f\le
                         (\alpha-1)e^H\,\|(I-K_W)f\|_2^2 .
                 \qquad}                                          \tag{5}
$$
这一步不要求 $D(0)>0$。在 $D=0$ 处将比值按零取。这里所需 $H$ 可按测试而变，因而可以只检验原表事件之间的有向距离测试。尚未取得实际一般图的 $H=o(\log n)$。
