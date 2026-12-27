# 同一批极端记录通过各个中间格长

**研究推导，待复核。** 用[固定参照及实际穿越](../rarity/lift.md)、[对数半宽上的稀有测试](../rarity/peak.md)和[近远改动](../rarity/guard.md)。$\mu$ 是两律 $p,q$ 的等权混合，$L_J=\log(p_J/q_J)$，$g_J=\tanh(L_J/2)$，$\epsilon$ 是粗测试 $\Gamma$ 的符号，$\pi=\mu(\Gamma)$。细格到粗测试的倍率 $H=b^k\asymp d^{-\varepsilon}$。只用预定的共同通道。固定 $0<\nu<1/12$，置
$$
        R=\lfloor H^{1+\nu}\rfloor,\qquad
        S=\lfloor H^{1-\nu}\rfloor,\qquad \Lambda=B_{8R}.
$$
用[放宽后的小盒 (1)](../rarity/mesh.md#远外沿可以移近)的乘积上盖，幂 $M>100/(\varepsilon\nu)$。

## 结论

任取互为整数倍的第 $l$ 层格距 $W=b^l\le H^{1-2\nu}$。给定细表后，在任意固定平移的网格上真实做 $l$ 步通道。取 $Y_W$ 为所有 $W$ 格胞中胞心在 $B_{9R}$ 内的输出。可以是产生 $\Gamma$ 时经过的同一张表，也可重新用独立私有数。给 $J_W$ 时可直接取 $Y_W$，也可在已经读到它的基础上任意加读。附加资料的两侧取各自真实的联合律。则有固定 $c,c'>0$，对至多 $H^9$ 份这样的记录同时有
$$
   \boxed{\quad
      \mu\left\{\epsilon L_\Lambda>cS,\
                  \epsilon L_{J_W}>c'S/W\ \text{对每份指定记录}
                    \ \middle|\ \Gamma\right\}\ge\lambda/3 .
      \quad}                                                       \tag{1}
$$
可特别取所有整数平移相位，及同一层若干[逐档开缝](grade.md)的表。这些表即使在无须前述分隔上盖的任意位置上增加其它档，也仍保留 (1)。每张表分别从细表启动，各自的私有数如与 $\Gamma$ 共用，要求在投掉单一小盒的邻近末位后，其在盒内的试验不再与 $\Gamma$ 剩下部分共用私有数。

## 在细端先将阈值提高

在[整表两向极端 (1)](../rarity/gap.md)的证明中直接取 $n=S$，外盒照上式。这是因为 $n\ll R$，每一份低层局部势及其好事件仍属于[放宽后的小盒 (1)](../rarity/mesh.md#远外沿可以移近)的范围。截掉高阶的 $e^{-c_1 n}$ 仍吸收所有固定幂。好事件总数和单项体积上盖均未超过该页原用的 $H^2$ 盒产生的粗界，故充分缩小 $c$ 就有
$$
         \mu\{\epsilon L_\Lambda>cS\mid\Gamma\}\ge\lambda/2 .
                                                                    \tag{2}
$$

## 由上到下保留全部记录

给 $W$ 取 $h=\lfloor S/W\rfloor$。从 $Y_W$ 起按[共同顶部的补读 (2)](excision.md#每条路径留下同一个粗盒)，目标为 $\Lambda$ 全部字母，本次不挖孔。$Y_W$ 足够大，因为附加的 $C h$ 厚度在细格单位只到 $C S=o(R)$。$W=1$ 时无需补读。任一步已读 $Z$、新读 $U$、本地旧资料 $Z_0$ 满足
$$
   |g_{ZU}-g_Z|\le 4(|g_{Z_0 U}|+|g_{Z_0}|)+E_{Z,U},
                \qquad E_\mu E_{Z,U}\le C e^{-c_0 h}.
$$
这里保留该证明中的条件积标签 $\widehat g_{ZU}$。实际用的是较强的两项
$$
 \begin{aligned}
   E_\mu|g_{ZU}-\widehat g_{ZU}|&\le C e^{-c_0 h},\\
   \operatorname{arctanh}\widehat g_{ZU}
           -\operatorname{arctanh}g_Z
       &=\operatorname{arctanh}g_{Z_0 U}
           -\operatorname{arctanh}g_{Z_0}.
 \end{aligned}                                                       \tag{3}
$$
它们只用完整相邻档环，没有在另一侧的记录上直接控制隐藏后验。

取 $\Delta>0$ 为充分小的固定数，设 $\Phi_h(g)$ 是将 $2\operatorname{arctanh}g$ 截在 $[-\Delta h,\Delta h]$ 的函数。它在 $[-1,1]$ 上的 Lipschitz 常数至多 $C e^{\Delta h}$。在 (3) 中取 $\Delta<c_0/2$，对所有步骤及路径同时，第一行对 $\Phi_h$ 的影响之和除 $O(d^{10})$ 的概率外至多 $d$。确实 $h\gtrsim H^\nu$，而总步数至多 $C H^9 R^3\log H$。

每个本地标签只读同一小盒 $B_{C S}$ 及私有数，所以在任一侧
$$
       P\{|g_{Z_0 U}|>d^{1/4}\}+P\{|g_{Z_0}|>d^{1/4}\}
                              \le C d^{3\rho/4}(1+S)^{a\rho}.
$$
用小盒乘积及步数求和，这些例外在 $\Gamma$ 下总条件概率是 $o(\lambda)$。这里 $\varepsilon<1/(1000(1+a))$ 且 $\lambda\ge d^\theta$，$\theta<\varepsilon/100$。在其余样本上，(3) 第二行使每个 $\Phi_h$ 增量另付至多 $C d^{1/4}$，求和仍趋零。因此同一份路径上
$$
                     |\Phi_h(g_{\rm end})-\Phi_h(g_{Y_W})|=o(1)
$$
一致成立，除去 $\Gamma$ 下 $o(\lambda)$ 的条件质量。

对任意两份嵌套记录 $I\subset J$ 有
$$
     \mu\{\epsilon L_I>B,\ \epsilon L_J\le B/2\}
                                      \le 2e^{-B/2}.               \tag{4}
$$
因为 $1-\epsilon g_J$ 在给出 $I$ 后的均值为 $1-\epsilon g_I$。将此式先用于终点加读了 $\Lambda$ 以外的格胞和历史，取 $B=cS$，并令 $\Delta<c/2$。在 (2) 事件上 $\epsilon\Phi_h(g_{\rm end})=\Delta h$，所以 $\epsilon L_{Y_W}\ge\Delta h-o(1)$。再对 $Y_W\subseteq J_W$ 用 (4)，所有费用除以 $\pi$ 再求和仍可忽略。即得 (1)。

本页给出了同一份大盒在任意中间倍率的下界。若 $W=H^{1-2\nu}$，得到 $H^\nu$ 量级。此时[多盒比较 (4)](../rarity/grid.md#使用另一份律的观测样本)的长宽比已是 $H$ 的 $3\nu$ 次幂量级，不能单用该页推出冲突。
