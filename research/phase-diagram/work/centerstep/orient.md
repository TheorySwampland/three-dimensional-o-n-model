# 在稀疏标记处作独立虚角偏转

**研究推导，待复核。** 任意有限连通铁磁单位球面图，$N\ge2$。写 $z=Y+\mathrm i X$，$X,Y$ 为正交坐标。非空点集 $S$ 每点一枚仿射标记，$0<b\le1$。用零场图乘
$$
 W(r)=\prod_{j\in S}(1+p_j z_j+q_j\bar z_j),\qquad
                 p_j=\tfrac12 b e^{r_j},\quad
                 q_j=\tfrac12 b e^{-r_j}.
$$
$r\in\mathbb R^S$。配分为 $Z(r)$，记 $F(r)=\log Z(r)$，归一化积分为 $\langle\cdot\rangle_r$。给定平面外分量后按角展开，各项积分非负，配分正。一般 $r$ 下不用复权本身作概率。记
$$
    U_k(r)=\langle z_x^k\rangle_r,\qquad
             m_k(b)=U_k(0),\qquad k=1,2,\ldots .
$$
实标记时 $m_1$ 是根 $x$ 的磁化。以 $m_j^-$ 表示在 $r=0$ 时去掉 $j$ 自己标记后的 $Y_j$ 均值。置
$$
          \eta=\max_{j\in S} b m_j^- .
$$
在[固定强度的表 (1)](lift.md#结论)上，以上 $S$ 取该文已选表 $R$，可以取 $\eta\le C b L^{-\xi}$，因为撤去自身后的核只差固定倍数。

## 比较式

设 $|r_j|\le t$，令 $\rho=\eta e^{2t}$。则
$$
 \boxed{\quad
    0\le\nabla^2 F(r)\le 2\rho I,\qquad
    0\le F(r)-F(0)\le\rho\sum_{j\in S}(r_j-\bar r)^2 .
      \quad}                                                        \tag{1}
$$
这里 $\bar r$ 是算术平均，第一项为矩阵序。实际上 Hessian 是图的带权 Laplace 矩阵，每点的对角元至多 $\rho$。这个费用不含单点强度平方的独立项。

设 $b\cosh t\le1$，$\varepsilon_j$ 是相互独立的等概率正负号，**不按配分加权**。若 $\rho\le1/8$，则
$$
 \boxed{\qquad
  e^{-Ck\rho}m_k(b\cosh t)
       \le \mathbb E_\varepsilon U_k(t\varepsilon)
       \le e^{Ck\rho}m_k(b\cosh t).
       \qquad}                                                      \tag{2}
$$
可把 $U_k$ 换成 $\langle\bar z_x^k\rangle$。并且在零偏转处有精确式
$$
       \boxed{\qquad
        \sum_{j\in S}\partial_{r_j}^2 U_k(0)
                                = b\partial_b m_k(b).
                \qquad}                                            \tag{3}
$$
特别若 $W_1$ 有[固定强度处的反向斜率 (8)](lift.md#固定强度处的反向斜率)，则单荷读数的偏转 Hessian 有严格负的迹，绝对值至少为磁化的固定倍数。

## 保留两荷的仿射因子

先允许各点不同的 $p_j,q_j>0$，只要 $4p_j q_j\le1$。按[实锥符号的辅助变量](../../../ising-to-o-n/work/longitudinal-zero/symbol.md#每个点单独消去一个波算子)取 $Q(y)=y_0^2-|y'|^2$，$s_j=(X_j,V_j)$。取满足 $a=1+p_j q_j a^2$ 的正解，并置
$$
         y_0=\tfrac12 a(q_j-p_j),\qquad
         y'=-\tfrac12a(p_j+q_j)e_Y.
$$
那么
$$
         -Q(y+(\mathrm i X_j,-V_j))
                    =a(1+p_j z_j+q_j\bar z_j).
$$
所有辅助向量都可在同一实锥稳定逼近中保留，见[保留辅助变量](../oneaxis/knob.md#保留辅助变量)。对任意实际点还可先插入若干枚正、负荷。因为 $z_i$ 与 $-\bar z_i$ 的插入是两个实闭锥同向的源微分，见[单点极点](../oneaxis/match.md#一类荷源的极点)。每次对逼近多项式沿同向实方向求导后仍稳定或恒零，实际读数为正者由非负角展开固定符号。

随 $r_j$ 增加，$a$ 不动，$\partial_{r_j}y$ 的时间分量 $-a(p_j+q_j)/2$ 为负，空间模为 $a|p_j-q_j|/2$。所以这是与插入 $z_x$ 同向的实锥方向。在不同辅助向量之间，或辅助向量与实际点的荷源之间，对配分取这两个同向的一阶方向后二阶对数导数非正。具体可把两方向分别用两实参数特化，所得实稳定多项式的对数对第一参数求导后，作为第二变量的函数在上半平面虚部非正，在无根实点导数因而非正。传极限时只在非零值处求导。

所以 $F_{ij}\le0$ 对 $i\ne j$ 成立。又 $F(r+c\mathbf1)=F(r)$，因为角展开只留总荷相消的项。于是 Hessian 行和为零。每个 $U_k$ 在任意坐标上不增。事实上顺次插入 $z_x$，在前面若干枚已插入的配分上再求一次对数源导数，各步分别不增且非负。$k>|S|$ 时读数恒零，$k\le |S|$ 时可在正边连通图上从 $x$ 送 $k$ 枚荷到不同点，从而各步严格正。同样，逐次插入 $\bar z_x$ 的读数在每个坐标上不减。由
$$
            U_k(r+c\mathbf1)=e^{-kc}U_k(r)
$$
得 $e^{-kt}U_k(0)\le U_k(r)\le e^{kt} U_k(0)$，负荷也一样。对撤去某一枚标记的图，此比较同样有效。

另有
$$
                       |b\partial_b m_k|\le k m_k.                 \tag{4}
$$
这里要控制单独改变 $p_j$ 或 $q_j$，因 $a$ 此时会变动，另作一次计算。只看顺次插入中的一步，在已插入若干枚 $z_x$ 的图上先撤下 $j$ 的标记。写 $U=\langle z_x\rangle$，$l=\langle z_j\rangle$，$n=\langle\bar z_j\rangle$。由两个同向或反向的锥源，
$$
            A=-\operatorname{Cov}(z_x,z_j)\ge0,\qquad
            B=\operatorname{Cov}(z_x,\bar z_j)\ge0.
$$
把该标记加回后，下一枚插入比值为
$$
                U+\frac{-p_j A+q_j B}{1+p_j l+q_j n}.
$$
它关于 $p_j$ 不增，关于 $q_j$ 不减。若撤下以后因荷数不足致已有配分为零，可先在图上加趋零的两荷实正源，再取极限。将各步相乘，看 $p_j\mapsto e^v p_j,q_j\mapsto e^{-v}q_j$ 的公共方向和两者都乘 $e^v$ 的方向，前者的导数给后者的绝对值上界，得到 (4)。在 $b=1$ 可从左侧传极限。

## 单点占用与偏转代价

记 $U^-_j,V^-_j$ 为在当前 $r$ 撤去标记 $j$ 后的 $z_j,\bar z_j$ 读数。上面的单荷比较给
$$
       p_j U^-_j+q_j V^-_j\le b e^{2t} m_j^-\le\rho .
$$
若撤去后无标记，两个读数都是零。条件于其它偏转参数，$Z$ 正比于 $1+p_j U^-_j+q_j V^-_j$。于是
$$
    F_{jj}=\frac{p_j U^-_j+q_j V^-_j}{1+p_j U^-_j+q_j V^-_j}
                         - F_j^2\le\rho.
$$
第一项恰是在非负角展开中 $j$ 标记实际给出一枚荷的概率。由 Laplace 矩阵性质，二次型至多 $2\rho I$。把 $r$ 减去均值，沿 $v r$、$0\le v\le1$ 积分，利用 $F_j(0)=0$ 即得 (1)。在原点 $\partial^2_{r_j}W=b\partial_{b_j} W$，其中 $b_j$ 表示只改变该处系数。因配分的偏转一阶导数为零，商的偏转二阶导数也满足这一等式。加总即得 (3)。

## 积掉独立正负号

先令 $\varepsilon$ 各处仍独立，正号概率改为 $(1+\delta)/2$，再按 $Z(t\varepsilon)$ 加权归一。记所得概率 $\nu_\delta$。在给定其它号后，单点的正负号赔率在
$$
     \frac{1+\delta}{1-\delta}\,[ (1+\rho)^{-1},\ 1+\rho ]
$$
中，由上面的撤标记计算可见。故 $\nu_{-2\rho}$ 被公平乘积律按坐标序支配，$\nu_{2\rho}$ 则支配它。这里逐次给出各号，给定过去的概率是完整条件概率的平均，可用共同均匀变量耦合，不用偏转测度的正关联。

另一方面，按 $\nu_\delta$ 平均读数时，只需在分子分母中按原独立的偏号平均每个仿射因子。所得两荷参数为
$$
        \bar p=\tfrac12 b(\cosh t+\delta\sinh t),\qquad
        \bar q=\tfrac12 b(\cosh t-\delta\sinh t).
$$
以 $\ell=\operatorname{artanh}(\delta\tanh t)$，$\bar b=b\cosh t\sqrt{1-\delta^2\tanh^2 t}$，由共同偏转等式得
$$
                   \nu_\delta U_k=e^{-k\ell}m_k(\bar b).
$$
把两个支配关系代入 $U_k$ 的单调性，并用 (4) 比较 $\bar b,b\cosh t$，就得到 (2)。

## 每处角度可不同

(2) 还有一个方便的用法。给定共同上端 $0<b_*\le1$，任取 $0\le t_j\le t$，在 $j$ 处从 $b_j=b_*/\cosh t_j$ 出发，取独立偏转 $r_j=t_j\varepsilon_j$。若 $m_j^{-,*}$ 表示**共同上端**撤去自己后的读数，置
$$
                \rho_*=e^{2t}\max_j b_* m_j^{-,*}.
$$
只要 $\rho_*\le1/8$，便有
$$
            \mathbb E_\varepsilon U_k(r)
                      \in e^{[-Ck\rho_*,Ck\rho_*]}m_k(b_*).
                                                                    \tag{5}
$$
确实相对于上端，两荷参数逐个都在乘 $e^{\pm2t}$ 的范围内。用证明 (4) 中的 $p_j,q_j$ 分量单调性和公共偏转，可得各撤标记单荷读数至多是上端的 $e^{2t}$ 倍。因 $p_j+q_j=b_*$，占用项至多 $\rho_*$。偏号积分后两个新参数分别为 $b_*(1\pm\delta\tanh t_j)/2$。这些参数夹在对上端作 $\pm C|\delta|$ 公共偏转的两个角表之间，次序用 $p$ 递增、$q$ 递减。应用同一夹逼证明即得 (5)。这里逐坐标比较时要保持 $4p_j q_j\le1$，从较小 $p$、较大 $q$ 到相反的一端时，可先减 $q$ 再增 $p$。
