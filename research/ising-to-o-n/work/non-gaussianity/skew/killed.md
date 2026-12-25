# 未接入的经验核逐样本受相应狄利克雷核支配

**研究推导，待复核。** 用[给定未接入桥的单一高斯场](probe.md#结论)的全空间版本，沿用该页的底表、块组 $\mathbf c$ 及 $Q_v$。下文的经验核是保留整批未接入探针的实际占用以后得到的**单份核**。$N=3$ 时所选块和原磁场取自原来零场极限。一般固定有限 $N\ge3$ 先取删桥底表的平均极限。

## 结论

记 $\mathcal L=-\Delta/(4\pi)$，$v\ge0$ 光滑紧支，$G_v=(\mathcal L+v)^{-1}$。$G_v^{\mathbf c}$ 表用内积
$$
     (u,w)_{\mathcal E_v}
         =\frac1{4\pi}\int\nabla u\cdot\nabla w+\int vuw
$$
把 $G_v f$ 投影到 $\dot H^1$ 中在每个 $c_j$ 几乎处处为零的子空间。则对几乎每份保留资料，
$$
 \boxed{\begin{gathered}
            0\le Q_v(x,y)\le G_v^{\mathbf c}(x,y)
                              \quad(dx\,dy\text{ 几乎处处}),\\
            (\mathcal L+v)Q_v f\le f
              \quad\text{按分布，任意非负光滑紧支 }f .
 \end{gathered}}                                                     \tag{1}
$$
两行都可以同时用于全部上述 $v$。此处不声称余下的杀死仅发生在给定磁块上。

## 磁块上的零值

先论 $Q=Q_0$。按[单核的条件律](probe.md#高斯律和预解式)，$0\le Q\le G$ 按二次型成立。每个 $c_j$ 在紧区上牛顿能量有限。事实上在底表未加门槛的期望下，按全部块相加的 $c(dx)c(dy)$ 受 $G(x-y)\,dx\,dy$ 支配，因为它们由真正两磁腿的条件均值上控，先用固定门槛和非负光滑乘积窗再取极限即可。用 $G^2$ 局部可积即得无穷能量块的强度为零。这一单块零测结论也可用于任意固定组的阶乘取样，因各个门槛以上的块数有统一高矩，可先截住块数。故使用[能量中的取值](../replica/balayage.md#狄利克雷比较)来定义零值子空间。

对单个 $c_j$ 和实光滑紧支 $b$，令 $h_l=\eta_l*(b\,(\eta_l*c_j))$，母窗取非负对称。则
$$
                   Q(bc_j,bc_j)=0 .                                \tag{2}
$$
确实给定 $\mathbf c,\Lambda,X_{\rm out}$ 后，在所选的公平号上读出 $P_l(X)(b)$ 中只含第 $j$ 枚号的一次系数，恰为 $X_{\rm out}(h_l)$。极限 $P(X)(b)$ 不含这些号，故此系数在局部门槛取样中二阶均方趋零。由给定 $\mathbf c,\Lambda$ 后的单一高斯律，其条件二阶矩正是 $Q(h_l,h_l)$。$h_l$ 在牛顿能量范数趋于 $bc_j$，用测度平滑的能量收敛，再以 $C_b l$ 乘稍大紧区上 $c_j$ 的平滑估计乘窗的交换误差即可。由 $Q\le G$ 和 Fatou 得 (2)。

按 [预解式 (1)](probe.md#结论)，$0\le Q_v\le Q$ 按二次型成立。因 $Q_v\le G$，$u=Q_v f$ 属于 $\dot H^1$。具体地，$h\mapsto Q_v(f,h)$ 在牛顿能量范数连续，按对偶由一份 $\dot H^1$ 函数表示。由 (2) 及 Cauchy，$u$ 在每个 $c_j$ 几乎处处为零。先对可数稠密的 $b,f$ 使用即可。

## 从任意大附加势到分布不等式

先有 $u\ge0$，并且对任意非负光滑紧支 $w$，
$$
              u=Q_{v+w}(f+w u)
                          \le G_{v+w}(f+w u) .                      \tag{3}
$$
第一式由预解式相减，第二式用未接入测度受布朗桥支配得到的逐点上界和 $f+w u\ge0$。例如先对光滑窗应用，再用 $0\le u\le G f$ 和核的局部可积性延拓。

给任意非负光滑紧支 $\varphi$，取 $\chi\ge0$ 光滑紧支在其支撑上恒一，令 $w=t\chi$。设 $z_t=G_{v+w}(f+w u)$。它最小化
$$
           \tfrac12\|z\|_{\mathcal E_v}^2-\int fz
                           +\tfrac t2\int\chi(z-u)^2 .
$$
用 $u$ 本身作竞争者并对前两项配方，得 $\int\chi(z_t-u)^2\to0$。而 (3) 给 $z_t\ge u$。于是
$$
    \langle z_t,(\mathcal L+v)\varphi\rangle
        =\langle f,\varphi\rangle
                    +t\int\chi\varphi(u-z_t)
        \le\langle f,\varphi\rangle .
$$
令 $t\to\infty$ 得 (1) 第二行。

最后用 $(u-G_v^{\mathbf c} f)_+$ 测试这个分布不等式，非负 $\dot H^1$ 测试可按能量范数由非负光滑紧支测试逼近。所选正部仍在同一零值子空间内，故 $G_v^{\mathbf c} f$ 对它满足等式。两式相减，正部的 $\mathcal E_v$ 范数平方至多零，得第一行。投影核的存在和逐点解释可按[多块零值约束](../replica/obstacle.md#零值约束传至整条路径)的变分法，或由非负乘积测试先定义相应测度。
