# 以弱端的角响应作权时，扣量前后共用同一份终窗

**研究推导，待复核。** 采用[弱桥末图的时间切口](../frame/fresh.md#真实时间的切口)的三维零场最近邻单位球面，$N=3,4$，偶周期磁化率端点在原温度取周期热力学极限，假设 W。沿 $3/2<\rho<2$ 的宽二荷纪录、向外幂 $1+\delta>1$ 及该页有效尺度极限，初表 $q$ 可为已约定的旧桥后合格余表。保留非负非零磁窗 $f$、任意非负弱端 $W$、$V_q(W,f)=1$，记 $p_f=G*f$，$\alpha=1/\sqrt2$。对当前尺度 $s$，时间单位为 $m=s^3 b_s$。

## 两张角表

实轴 $X,Y,Z$ 取 $\sqrt2$ 倍实际坐标，点腿不带磁单位，磁窗权已含 $s^{-3}/\sqrt{g_s}$。加实场 $\lambda Y(f)$，$\lambda\ge1$ 固定，场后整图期望为 $\mathbb E_\lambda$。给出 $(Y,Z)$ 平面及其补块的平方半径，条件平面表为 $a$，在补块读
$$
                        K(u,v)=\widehat E[X(u)X(v)] .
$$
帽号表示给出半径后的期望。两块独立，$K$ 半正定且逐项非负。置
$$
   H(i,j)=\widehat E[Z_i Z_j],\qquad
   v_i=H(i,f)=\lambda^{-1}\widehat E Y_i,\qquad v_W=H(W,f).
$$
给出半径后，另在角图取一条未归一的指定横桥 $\gamma:W\to f$，以 $d\mu^\lambda_{Wf}$ 表其[带场实际时间](../duplicate/angle.md#两处用同一平面)测度，总质量 $v_W$。写 $a'=a-T^\gamma$、$v_i'=v_i(a')$。补块的 $K$ 不变。按[共同染色](../traceaxis/color.md#一份公共的底层测度)，积分次序
$$
                      \mathcal M_\lambda=\mathbb E_\lambda\int d\mu^\lambda_{Wf}
$$
也可理解成先按真实整图桥测度乘上末图配分比，再按末图实场重新分块，得到 $a'$。设 $\mathop{\mathrm{Lim}}$ 指先取上述热力学和格距上极限，再取 $\lambda\to\infty$ 的上极限。固定 $\lambda$ 时，$\mathcal M_\lambda$ 的质量趋一。

在 $f$ 有正底的内紧盒上取非负光滑钟 $\psi$，置
$$
       r_i=\psi(i/s)v_i/m,\qquad r'_i=\psi(i/s)v'_i/m,
                     \qquad b=\alpha\psi p_f .
$$
$b$ 作磁窗，$r,r'$ 已是点权。则
$$
 \boxed{\begin{aligned}
       &\limsup_{s\to\infty}\mathcal M_\lambda K(r-r',r-r')
                                                 \lesssim 1/\lambda ,\\
       &\limsup_{s\to\infty}\mathbb E_\lambda v_W K(r-b,r-b)
                                                 \lesssim 1/\lambda .
 \end{aligned}}                                                     \tag{1}
$$
两处隐常数不依赖 $W$。第二行的 $v_W$ 留在期望内，不以其二阶矩计费。

还有按真实 $\gamma$ 全部微观资料选取的格点集 $D$。若在无场真桥下
$$
          \int d\mu^q_{W,f}(\gamma)\int L(D)\,d\mu^{q-T^\gamma}_{f,f}
                                    \longrightarrow0 ,
                  \qquad  L(D)=\sum_{i\in D} T_i/m ,
$$
则在带场共表有
$$
 \boxed{\qquad
     \mathop{\mathrm{Lim}}\mathcal M_\lambda
             \big[K(r_D,r_D)+K(r'_D,r'_D)\big]=0 ,
            \qquad  u_D=u\,\mathbf1_D .
       \qquad}                                                       \tag{2}
$$
只对观察紧盒以内的 $D$ 作假设即可。$D$ 也允许依真实停法报告选取。这里 (2) 控制在弱桥的**原始条件角表**上取的能量，因此将来若要使用同一份 $D$，可以把已用时间加回。

## 两臂换成三臂

在原角图上记 $P_{ij}$ 为两条指定横桥从 $i,j$ 分别到 $f$ 的共表质量，$P_{Wij}$ 加上一条 $W\to f$。记 $P(Wi;jf)$ 为约定两条桥分别从 $W$ 到 $i$、从 $j$ 到 $f$。以上均把场留在扣后的表。由[同号和反号比较 (3)](meeting.md#反号腿与有限图比较)及[逐路角图比较 (4)](../duplicate/angle.md#逐路差和双角上界)，
$$
 \begin{aligned}
    0&\le v_W P_{ij}-P_{Wij}
             \le 2\lambda^{-2}\{P(Wi;jf)+P(Wj;if)\},\\
    0&\le v_i v_j-P_{ij}\le \lambda^{-1}\sqrt{2P_{ij}H(i,j)} .
 \end{aligned}                                                       \tag{3}
$$
第一行用的两荷源强度是 $\lambda/\sqrt2$。所有指标可重合。

以下对双指标乘 $K(i,j)\psi(i/s)\psi(j/s)/m^2$，再求和取 $\mathbb E_\lambda$。用 $[\,\cdot\,]_d$ 表其中只取 $1\vee |i-j|_\infty\asymp ds$ 的二进档，总和记为 $[\,\cdot\,]$。$P(Wi;jf)$ 正是弱桥在 $i$、$j$ 先后两刀，中段染 $X$。$P_{Wij}$ 是共表上的弱桥和一条 $f\to f$ 新桥在 $i,j$ 先后两刀，前后与弱桥都在角图。按[时间切口](../traceaxis/active.md#普通链的绝对时间)重接即可，也包括同一停留的两刀。三项总和都有一致上极限，以[撤场及高矩](../frame/fresh.md#两份带场测度)计算。

具体地，对任意充分小 $\epsilon>0$，
$$
 \begin{aligned}
     [v_W P_{ij}]_d&\lesssim d^{3-\rho-\epsilon},\\
     [v_W H(i,j)]_d&\lesssim d^{3-2\rho-\epsilon}.
 \end{aligned}                                                       \tag{4}
$$
同[两档距离 (4)](../frame/fresh.md#重合位置的费用)，固定 $\lambda$ 时同时对全档有界，常数可依赖 $\lambda$，每个固定档在格距上极限中常数可取为共同的。第一行由 (3) 首行，三份真桥两刀都用所引页的最大胞时间和全盒时间高矩。弱桥本身的分格用[弱桥所在层的分离项](../frame/adjacent.md#求和)在未限制小集时的原幂，即使用[单锚点求和](../frame/stay.md#只固定一个标记)那一档的 $a(3-\rho)-O(1)$，$a$ 可取任意大的固定奇数。因此也能令最大胞的损失小于 $\epsilon$。

第二行用角图横向的 Griffiths 比较
$$
             v_W H(i,j)\le\widehat E[ Z(W) Z(f) Z_i Z_j ] .
$$
确实在圆内再给出 $Z$ 的平方表，两份零场符号二点同随此表增加，先用符号的第二 Griffiths，再用两块格条件，见[两对的比较 (2)](../fock/crowd.md#同一份半径上的估计)。右边为
$$
        P(Wf;ij)+P(Wi;jf)+P(Wj;if).
$$
前一项在 $[\,\cdot\,]_d$ 下就是[弱桥后横向二荷 (3)](../frame/fresh.md#均值中的两张核)中的 $\overline B$，其余两项已估过。这证明 (4)。

## 正差与历史选集

因 $3-3\rho/2-\epsilon>0$，按 (4) 逐档 Cauchy，再用 (3)，得
$$
       \limsup_{s\to\infty} [v_W v_i v_j-P_{Wij}]
                                             \lesssim 1/\lambda .
$$
这里先在固定场下舍去任意小的尾档。条件角图上 $v'_i\le v_i$，故
$$
 K(r-r',r-r')\le K(r,r)-K(r',r').
$$
而 $\mathcal M_\lambda K(r',r')\ge[P_{Wij}]$，由在 $a'$ 上用 (3) 的第二行，再用指定配对的读序无关性。于是得到 (1) 第一行。又按[末图的角图换端](../frame/fresh.md#在第二刀换端)，
$\limsup_s\mathcal M_\lambda K(r'-b,r'-b)\lesssim1/\lambda$。三角不等式给第二行。

证明 (2) 时，先在末图使用同一角图比较。$C-D$ 的逐项非负差仍由所引页 (5) 的 $O(1/\lambda)$ 支付。余下项为在末图新桥的两枚有序时间同时限在 $D$ 内。固定 $\lambda$ 先撤去实场，再由假设及时间高矩知该项趋零。故 (2) 对 $r'$ 成立。逐项非负性给 $K((r-r')_D,(r-r')_D)\le K(r-r',r-r')$，用 (1) 即得 $r$ 的结论。
