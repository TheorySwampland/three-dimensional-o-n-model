# 在同一份穿带报告中使三阶和四阶检验按带宽缩放

**研究推导，待复核。** 在[逐点回归](regression.md)的试验中，只给回归坐标添独立高斯噪声，采样仍读原自旋。最高次的检验平方可多除以带宽的一次或二次幂，低次的全部费用可付在访问点的例外内。若改用一个随报告变化的方差，还可完全取消低次费用。

## 有限维的分解

用[回归漂移](../positive/regression.md#回归的漂移与噪声)的记号，真实报告是
$$
    dY_\ell=\sqrt{\lambda_\ell}\,q_\ell ds+dB_\ell,\qquad 0\le s\le t
$$
其中 $q,U$ 为有界向量和有界实变量，速率在 $[0,1]$ 内可预测，$B$ 是独立于二者的标准布朗运动。另取独立标准高斯向量 $Z$，从不报告它。令
$$
     y=q+\sqrt{\tau}\, Z,\qquad
     p=\Pi_j U,\qquad r=U-p,\qquad V=\mathbb E_s p^2 .
$$
此处 $\tau>0$，$\Pi_j$ 在当前的条件二阶空间投影至 $y$ 的次数至多 $j$ 的多项式，常数也包括在内。$\mathbb E_s$ 包含对 $Z$ 的期望。固定 $j\ge1$。记
$$
 \begin{aligned}
    l_\ell&=\tau^2\mathbb E_s|\partial_\ell p(y)|^2,\qquad
    u_\ell=\|(\Pi_j-\Pi_{j-1})(r q_\ell)\|_{2,s}^2,\\
    H_\ell&=\kappa_s(r,y_\ell,\underbrace{y,\ldots,y}_j),
 \end{aligned}
$$
其中 $\partial_\ell p$ 只微分投影所得多项式的自变量，$H_\ell$ 的范数用全部有序坐标的平方和。则
$$
   \boxed{\begin{aligned}
       \|\Pi_j(r q_\ell)\|_{2,s}^2&=l_\ell+u_\ell,\qquad
             \sum_\ell l_\ell\le j\tau(V-|\mathbb E_sU|^2),\\
                        u_\ell&\le\frac{\|H_\ell\|^2}{j!\tau^j}.
   \end{aligned}}                                                   \tag{1}
$$

事实上，对任意次数至多 $j$ 的多项式 $F$，高斯分部积分给出
$$
   \mathbb E_s(r q_\ell F)
       =\mathbb E_s(r y_\ell F)
         +\tau\mathbb E_s[(\partial_\ell p)F]
         -\tau\mathbb E_s[r\,\partial_\ell F].
$$
最后一项恒为零；若次数至多 $j-1$，第一项也为零，故低次投影恰为 $\tau\partial_\ell p$。给定 $q$ 后，按 $Z$ 的 Hermite 展开计算 $\tau\mathbb E_s\|\nabla p\|^2$，每项的平方范数只乘上其次数，故至多是条件方差均值的 $j$ 倍。这给出第一行。

若 $F$ 属于与低次正交的第 $j$ 次部分，只剩第一项。该空间由 $(1-\Pi_{j-1})y^{\otimes j}$ 的坐标张成，后者与 $r q_\ell$ 的内积就是 $H_\ell$。这是因为 $r$ 与任意至多 $j$ 枚 $y$ 的乘积正交，展开累积量时只有全体同组留下。相应 Gram 在对称张量上至少为 $j!\tau^j I$，只取给定 $q$ 后 $Z$ 的第 $j$ 阶 Hermite 部分即可。由此得 (1) 第二行。

还允许 $\tau=\tau(s)$ 为确定的正光滑函数。这时 $V$ 的漂移为
$$
    \boxed{\qquad
       \sum_\ell\left[
             \lambda_\ell u_\ell+
             \left(\lambda_\ell-\frac{\tau'}{\tau^2}\right)l_\ell
                 \right]ds .
             \qquad}                                               \tag{2}
$$
确实固定 $\tau$ 时，[投影漂移 (3)](../positive/regression.md#回归的漂移与噪声)中对 Gram 和投影内积的求导不要求观测坐标属于投影空间；投影基只需在后验更新前已固定。对 $Z$ 积分后基的各矩是有界 $q$ 的多项式，Gram 正定，故该计算仍给 $\sum_\ell\lambda_\ell(l_\ell+u_\ell)$。另一方面
$$
               V=\max_F\mathbb E_s[2UF(y)-F(y)^2]
$$
只需在最大点 $F=p$ 对显式的 $\tau$ 求导。多项式系数由可逆的 Gram 光滑确定。对高斯热核微分，得到 $\mathbb E_s[r\Delta p-\|\nabla p\|^2]=-\sum_\ell l_\ell/\tau^2$。在固定的紧时段上 $\tau$ 有正下界及有限上界，投影范数由 $\|U\|_\infty$ 控制，(1) 及 $q$ 有界使各项可积，可直接取期望。

## 真桥与首达点

取[逐点回归的试验](regression.md#试验)的三维零场最近邻单位球面模型，固定有限整数 $N\ge3$，取偶周期磁化率端点的平移不变周期极限态。沿该文 W 及宽纪录，使用该文非负两镜像窗、$\mathcal B>\mathcal L$、$S,q,U,d,t$ 和 $B_i(s)$。另设
$$
       L_i=\sum_{a=1}^N l_{i,a},\qquad
       D_i=\sum_{a=1}^N u_{i,a},\qquad
       F_i=\sum_{a=1}^N\|H_{i,a}\|^2 .
$$
固定 $j=1$ 或 $2$，常数 $\delta>0$ 充分小。可用以下任一种报告，按确定细网格的左端 $s_-$ 设下一段速率，同点全轴同时读。

* 固定 $\tau>0$，当且仅当 $D_i+L_i\le\delta B_i$ 时速率为一，否则为零。
* 取 $\tau(s)=1/(2t-s)$，当且仅当 $D_i\le\delta B_i$ 时速率为一，否则为零。

允许以后重开。独立均匀取 $s\in[0,t]$。存在有统一正概率的事件，在该事件上有[真正的后验桥](current.md#在一份报告上同时保留所有割)的归一化穿带流 $\nu_s$，记 $p_i$ 为访问点 $i$ 的概率。则在事件上同时有
$$
 \boxed{\begin{aligned}
        p_i &\le C D_i(s_-)+e_i
             \le \frac{C}{\tau(s_-)^j}F_i(s_-)+e_i,\\
        e_i&\ge0,\qquad
        \sum_{i\in S} e_i\le
          \begin{cases}
                C/t+C\tau &\text{固定方差},\\
                C/t       &\text{变化方差}.
          \end{cases}
 \end{aligned}}                                                     \tag{3}
$$
$C$ 与 $\tau$ 无关。特别固定 $\tau=\epsilon d$，从 $\nu_s$ 抽取一条桥、从 $[-d,d]$ 均匀取整数高度 $k$，$I_k$ 是该桥从负端首次入此层的位置，则
$$
    \Pr\!\left\{F_{I_k}(s_-)\le a\,\frac{d^j}{R^2}
                   \mid\text{报告},s\right\}
      \le C\left(\frac{a}{\epsilon^j}+\epsilon+\frac1{td}\right).
                                                                    \tag{4}
$$
先固定 $\epsilon$ 充分小，再取 $a$ 充分小即可保留大部分首达点。

事实上，初始的二次与一次回归由反号对称相同，且方差不大于无噪线性回归的方差。在第二种方案中 $\tau'/\tau^2=1$，故两种方案按 (2) 及网格误差均有
$$
      \sup_{v\le t}\mathbb E V(v)
              \le\mathcal L+\delta\|\mu_0\|+o(1).
$$
这正是[回归版流的证明](regression.md#证明)所需的上界。网格可依赖 $\tau$，在每个固定 $R$ 先用 Gram 连续性取得任意小误差。仍由该证明得 $p_i$ 在非活动点至多为 $C$ 乘门槛左端，活动点只付总数 $C/t$ 的概率。可加入 $V(s_-)\le C$ 的要求，因 $V(s_-)\le\mathbb E_{s_-}U^2$。于是 (1) 给出 (3)。在 (3) 按 $F_i$ 小的点求和，使用 $|S|\le C R^2d$ 和每次只选一个高度，就得 (4)。

## 同一条终时路径

还可以用[终时的取样](history.md#统一的试验) $\mathbb Q$，此时 $\gamma$ 取自 $\nu_t$，再由它选 $I_k$。任取 $0<u\le t$，有
$$
 \boxed{\begin{aligned}
   &\mathbb E_\mathbb Q\sup_{|J|\ge u}
     \frac{1}{(2d+1)|J|}
       \sum_{k=-d}^d\int_J
         \mathbf1_{\{F_{I_k}(s_-)\le a\,\tau(s_-)^j/R^2\}}\,ds\\
   &\hspace{18mm}\le
       Ca+\frac C{du}+
       \begin{cases}
          C\tau t/(du)&\text{固定方差},\\
          0&\text{变化方差}.
       \end{cases}
 \end{aligned}}                                                    \tag{5}
$$
$J\subset[0,t]$ 允许看完报告与路径以后才选。特别在第一种方案中取 $u=t$ 和 $\tau=\epsilon d$，(4) 的尺度也在同一条终时桥上成立。

证明时在指标事件上 $D_i\le a/R^2$，故变化方差直接用[首达历史 (3)](history.md#同一批真点与任意时间集合)。固定方差也可对 $D_i+L_i\le2a/R^2$ 这样做。其余情况中，活动位置仍由路径的剂量预算承担。非活动位置则有 $\delta B_i(s_-)<2L_i(s_-)$。对每个网格左端可测的事件 $A$，
$$
   \mathbb Q\{A,\ i\in\operatorname{Tr}\gamma\}
       \le C\mathbb E[\mathbf1_A B_i(t)]
       \le C\mathbb E[\mathbf1_A B_i(s_-)]
$$
由终时给定步列的占时下界及逐点超鞅。取 $A=\{\delta B_i(s_-)<2L_i(s_-)\}$，按位置求和，由 (1) 得期望至多 $C\tau$。以整段 $[0,t]$ 覆盖这些时刻，再除以 $(2d+1)u$ 即得 (5)。

## 用真实自旋计算检验

取 $Q=q-\mathbb E_s q$，$W=Q+\sqrt\tau Z$，$C=\mathbb E_s QQ^\top$，写
$$
   p=\mathbb E_s U+b^\top W+W^\top A W-\operatorname{tr}(A(C+\tau I))
$$
其中 $A$ 对称，一次时取零。记 $\tilde r=\mathbb E_Z[r\mid q,U]$，即上述公式改用 $Q,C$ 后从 $U$ 中扣掉。则
$$
 \begin{aligned}
       \tau |b|^2+4\tau\operatorname{tr}(A C A)+2\tau^2\|A\|_{\rm HS}^2
                     &\le V-|\mathbb E_s U|^2,\\
        \kappa_s(r,y_i,y_j)
                     &=\kappa_s(\tilde r,Q_i,Q_j) \quad\text{一次},\\
        \kappa_s(r,y_i,y_j,y_k)
                     &=\kappa_s(\tilde r,Q_i,Q_j,Q_k)
                       -2\tau\sum_{\rm cyc}\sum_l
                                 A_{il}\kappa_s(Q_l,Q_j,Q_k)
                                      \quad\text{二次}.
 \end{aligned}
$$
此处下标都是实坐标。首式只保留给定 $q$ 后的高斯方差。后两式在倾斜 $e^{z\cdot y}$ 下对 $r$ 的均值求二阶或三阶导数即可；此时 $W$ 的高斯部分均值变为 $\tau z$，故二次项另产生 $-2\tau z^\top A\,\mathbb E_{s,z} Q$，$\mathbb E_{s,z}$ 指给定报告后按 $e^{z\cdot Q}$ 倾斜。其余新增项次数至多二，一次回归时至多一。以上所有检验都能由实际后验算出，仍需针对随报告改变的系数给出上界。
