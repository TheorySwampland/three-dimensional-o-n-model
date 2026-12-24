# 小占用真空圈的总方差与异圈正谱

**研究推导，待复核。** 三维最近邻铁磁球面，任意固定整数 $N\ge3$，取[周期磁化率端点](../../continuity/endpoint.md) $\beta_*$。在 W 和可积二荷纪录的共同子列上，假定普通二点核为牛顿核，故由[牛顿平台](../plateau/selector.md)有 $K_0=0$、$\alpha=1/\sqrt2$。下面给一个常数级的反证条件，只涉及无色真空圈。小指在一份固定窗内的占用小，未要求整圈直径小。

## 同一份总时间的两个读数

在偶周期图取[条件真空圈](../insert/sample.md#真空圈的大小)，含零步圈，强度参数 $\kappa=N/2$，每点总时间恒为一。取非零光滑紧支 $v\ge0$，记
$$
    v_i=v(i/R)/m_R,\qquad m_R=R^3 b_R,\qquad
    \ell(T)=\sum_i v_i T_i,\qquad \ell_\gamma=\ell(T^\gamma).
$$
对 $c>0$，置
$$
     U_c=\sum_\gamma \ell_\gamma e^{-c\ell_\gamma},
       \qquad I_c=\mathbb E^\circ\sum_\gamma
                                      \ell_\gamma^2 e^{-2c\ell_\gamma}.
$$
先取偶周期图热力学极限，再沿上述格距列取极限，合写成 $\lim_R$。只须用相应上、下极限时也如此约定。令 $\mathcal L_*$ 为[参考裸圈](../saturation/loop/process.md#一个参考计算)的空间占用测度，$\ell=\tau(v)$。有
$$
 \boxed{\begin{aligned}
     \lim_R \operatorname{Var}^{\circ} U_c
                  &=\kappa\int \ell^2(1-e^{-c\ell})^2\,d\mathcal L_*,\\
     \lim_R I_c   &=\kappa\int \ell^2 e^{-2c\ell}\,d\mathcal L_* .
 \end{aligned}}                                                      \tag{1}
$$
因而
$$
     \lim_{c\to\infty}\lim_R\operatorname{Var}^{\circ} U_c
         =V:=\kappa\alpha^2\iint v(x)G(x-y)^2v(y)\,dx\,dy>0,\qquad
     \lim_{c\to\infty}\lim_R I_c=0 .                                 \tag{2}
$$
例如若能在这类尺度上证明 $\operatorname{Var}^{\circ} U_c\le C I_c+o_R(1)$，其中 $C$ 对任意大的一列固定 $c$ 一致，就排除该分支。允许 $o_R(1)$ 依赖 $c$。实际只须在这些 $c$ 上把方差压到严格小于 $V$ 的统一水平。

证明的要点是先在有限图逐样本写成
$$
      U_c=\sum_i v_i-\sum_\gamma \ell_\gamma(1-e^{-c\ell_\gamma}).
                                                                    \tag{3}
$$
右端最后一项是每圈至少两访的读数，因为 $\ell(1-e^{-c\ell})=\ell^2\int_0^c e^{-s\ell}ds$。因此可用[指定真空表 (1)](../saturation/loop/palm.md#指定真空表)，分别取单圈和有序两枚互异圈，加回每枚强度因子 $\kappa$。最后一项的二次矩中，异圈部分趋于其一次均值极限的平方，单圈部分给 (1) 首式。$I_c$ 直接用一枚圈。(2) 由参考圈的[两访迹式 (3)](../saturation/loop/process.md#一个参考计算)和支配收敛。这里没有把一次占用的总和直接按参考 Poisson 律取极限。

## 直接用实际删圈后的余量

给定真空表，让各圈各自以概率 $e^{-c\ell_\gamma}$ 留下，彼此独立。余下的逐点总时间记作 $q_c$。这正是[全轴实际删除](../saturation/loop/process.md)在剂量 $c$ 的余表。有限图上
$$
 \begin{aligned}
       \mathbb E[v\cdot q_c\mid\text{真空表}]&=U_c,\\
       \operatorname{Var}(v\cdot q_c)
          &=\operatorname{Var}^{\circ}U_c+
             \mathbb E^\circ\sum_\gamma\ell_\gamma^2
                         e^{-c\ell_\gamma}(1-e^{-c\ell_\gamma}).
 \end{aligned}
$$
这里 $v\cdot q_c$ 用格点权 $v_i$。故其方差极限是 $\kappa\int\ell^2(1-e^{-c\ell})\,d\mathcal L_*$，也趋于 $V$。两份独立删除在同一真空表上得到的余量之差的二阶矩则趋零。先送格距再送剂量这一顺序不可交换。

## 占用阈值

上述现象还允许把试验权限在 $0<\ell_\gamma\le\delta$。取固定连续 $\rho:[0,\infty)\to[0,1]$，在 $[0,1/2]$ 等于一，在 $[1,\infty)$ 等于零，置 $F_\delta(u)=u\rho(u/\delta)$。同样有
$$
 \begin{aligned}
     \lim_R\operatorname{Var}^{\circ}\sum_\gamma F_\delta(\ell_\gamma)
              &=\kappa\int(\ell-F_\delta(\ell))^2\,d\mathcal L_*,\\
     \lim_R\mathbb E^\circ\sum_\gamma F_\delta(\ell_\gamma)^2
              &=\kappa\int F_\delta(\ell)^2\,d\mathcal L_* .
 \end{aligned}                                                       \tag{4}
$$
确实只把 (3) 中扣去的权改为 $\ell-F_\delta(\ell)$，除以 $\ell^2$ 后仍是有界连续测试。送 $\delta\downarrow0$，两行分别趋于 $V,0$。对确定一份小阈值也可以直接使用充分大的 $c$，无需对格点测度先作连续近似。

## 有限图的正谱

记 $B(q)=Z(q)\prod_i q_i^{\kappa-1}$ 为径向配分，非正边界外取零，$\mathcal L$ 取[裸圈测度](../driven/loop.md#指定圈)。写
$$
 d\mu(T)=\kappa\frac{B(\mathbf1-T)}{B(\mathbf1)}\,d\mathcal L(T),
  \qquad
 W(T,S)=\frac{B(\mathbf1)B(\mathbf1-T-S)}
                     {B(\mathbf1-T)B(\mathbf1-S)}.
$$
分母只在 $\mu\otimes\mu$ 支撑内使用。由[指定圈 (2)](../insert/sample.md#真空圈的大小)，对实读数 $|F(T)|\le C\ell(T)$，
$$
    \operatorname{Var}^{\circ}\sum_\gamma F(T^\gamma)
          =\int F^2 d\mu+
                      \iint F(T)F(S)(W(T,S)-1)\,d\mu(T)d\mu(S).
                                                                    \tag{5}
$$
左边对 $F=\ell$ 为零。实际有 $\int (W(T,S)-1)\ell(S)\,d\mu(S)=-\ell(T)$，因为移去给定圈 $T$ 后的总表恒为 $\mathbf1-T$。这一负方向与下列正方向并存。

限定到 $\varepsilon\le\ell\le\delta$，$0<\varepsilon<\delta$。此时 $\mu$ 有限，实对称核 $W-1$ 给 $L^2(\mu)$ 上的紧自伴算子。确实各径向幂的比至多一，由 $1-T_i-S_i\le(1-T_i)(1-S_i)$ 及 $\kappa\ge1$。方向配分有图依赖的有限上下界。写 $\Lambda_R(\varepsilon,\delta)$ 为该算子的谱上确界。则
$$
           \boxed{\qquad
          \lim_{\delta\downarrow0}\liminf_R
                 \sup_{0<\varepsilon<\delta}
                      \Lambda_R(\varepsilon,\delta)=+\infty .
                   \qquad}                                        \tag{6}
$$
上确界在每张有限图内取。由 (5)，只须用 $F=F_\delta(\ell)$ 的 Rayleigh 商。确实先在这张图上截去 $\ell<\varepsilon$，再令 $\varepsilon\downarrow0$，两项都回到未截断值，因为 $\sum_\gamma\ell_\gamma=\sum_i v_i$ 有限。最后用 (4) 即得。由此需要控制的是小占用部分的**正**谱。把大圈的任意固定个数比较到独立参考圈，单凭这一步未排除 (6)。
