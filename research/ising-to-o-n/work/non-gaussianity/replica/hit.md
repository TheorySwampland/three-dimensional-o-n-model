# 普通桥对穿过格盒的任意集合有跨尺度不可和的命中下界

**研究推导，待复核。** 三维最近邻、固定有限 $N\ge3$、零场单位球面，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态，先取热力学极限。用 $z=s^1+\mathrm i s^2$，$V(x,y)=\langle z_x\bar z_y\rangle$，$g_R=V(0,R e_1)$，$b_R^2=\langle z_0^2\bar z_{R e_1}^2\rangle$。假设 $\limsup_R Rg_R>0$。由[全列牛顿极限与二荷比较](../plateau/drift.md#全部充分大的半径可用)，$R g_R\to a>0$，全部充分大尺度都可作可积二荷纪录，$b_R$ 轴向不增，固定倍率内可比。记
$$
                   c_R=\frac{b_R}{\sqrt2\,g_R}\asymp Rb_R .
$$

## 结论

固定 $C\ge1$，$D_R=[-CR,CR]^3\cap\mathbb Z^3$。取非负、非零的光滑紧支函数 $f$，支于 $2C<|x|_\infty<C_1$。用窗 $F(i)=R^{-5/2} f(i/R)$，取[共同时间表](../traceaxis/active.md#普通链的绝对时间)中的一条 $F\to F$ 普通桥。其总质量 $V(F,F)\asymp1$，归一为概率后用 $\mathbb E,\Pr$ 记读数，$T_i\in[0,1]$ 是该桥在 $i$ 的实际总时间。则对所有 $i,j\in D_R$，置 $d=1\vee|i-j|_\infty$，有
$$
       \boxed{\qquad
             \mathbb E T_i\asymp b_R,\qquad
             \mathbb E[T_i T_j]\lesssim\frac dR b_d^2 .
               \qquad}                                             \tag{1}
$$
第一式是已有的一访。第二式对 $d\ll R$ 还保留两个外端的真实单位。证明用三个不同的复零方向，稳定性把两次时间切口与四枚外腿和一根外腿这两种上界联系起来。

特别地，若 $A\subset D_R$ 在某个坐标上至少取 $\delta R$ 个不同格点值，则在 $R=2^n$ 有
$$
    \boxed{\quad
          \Pr(\gamma\cap A\ne\varnothing)
              \ \gtrsim_\delta\
                   \frac{c_{2^n}^2}{\displaystyle\sum_{h=0}^n c_{2^h}^2}.
          \quad}                                                    \tag{2}
$$
常数与集合无关。也允许先独立取随机集合再给定该集合。若 $\sum_n c_{2^n}^2=\infty$，例如 $c_{2^n}=n^{-o(1)}$，右边不可和。特别是另一份独立抽取的任意格步曲线在盒内跨过固定比例距离即可应用。这里的独立性用于给定集合后仍保留原图普通桥的律，尚不能在读完旧路的余图上直接使用。

## 三个共用纵向的零方向

设 $i\ne j$。用复双线性内积，取
$$
    \xi=e_1+\mathrm i e_2,\qquad \eta=e_1-\mathrm i e_2,\qquad
    \omega=e_1+\mathrm i e_3 .
$$
三者自乘为零，$\xi\cdot\eta=2$，$\xi\cdot\omega=\eta\cdot\omega=1$。对磁窗 $H$ 置
$$
     B(H,L)=\int T_i T_j\,d\mu_{HL},\qquad
       K=\langle z_i^2\bar z_j^2\rangle,\qquad
       J(H)=\frac{1}{16\cdot4!}
                        \langle z_i^2 z_j^2\bar z_H^4\rangle .
$$
这里普通桥用未归一质量 $V(H,L)$。在任意有限图先取 $F,q$ 为非负窗。令 $H=xF+yq$，则
$$
  \begin{aligned}
     p(x,y)&=\left\langle z_i^2\bar z_j^2
                              e^{-\mathrm i\omega\cdot s_H}\right\rangle\\
            &=K-\tfrac12 B(H,H)+J(H)
   \end{aligned}                                                     \tag{3}
$$
是实稳定多项式，或恒零。

先核对次数和系数。按普通配对，$\omega$ 标签不能彼此相接，故其总数至多四。奇数次消失。用[格点矩阵切口 (1)](../tensor/cut.md#原格点恒等式)，在 $i,j$ 分别放 $\xi\xi^{\mathsf T},\eta\eta^{\mathsf T}$。两枚 $\omega$ 端自接为零，一枚标记单独留在余图时均值为零。两枚标记都在路上时两个时序的颜色因子都是二，抵消两磁标签从 $\sqrt2\,s$ 改为 $s$ 的系数 $1/2$。故
$$
                 \langle z_i^2\bar z_j^2
                         (\omega\cdot s_H)(\omega\cdot s_L)\rangle=B(H,L).
$$
四枚 $\omega$ 端必须各接一枚格点腿，此时把 $i,j$ 都改作正荷，四端改为负荷，每条路的颜色因子由一变为二，故得到 (3) 的 $J$。

稳定性使用[球面实锥 (1)](../../continuity/cone-source.md#实铁磁图)。另给 $i,j$ 两枚源 $-\mathrm i u\xi,-\mathrm i v\eta$。当 $x,y,u,v$ 都在开上半平面，各源在 $e_1$ 上的实部之和不小于横向虚部的模。可以先在每点加小的纵向正实背景使不等号严格。对 $u,v$ 各取二阶偏导再置零，撤去背景，所得正是 (3)。求导和取边界可在该文的稳定逼近上完成，不产生右端以外的相位，因为 $(-\mathrm i)^4=1$。固定支撑传热力学极限仍保持稳定或恒零。本页 $K>0$。

## 一外腿和四外腿

选内窗 $q$，支于 $i$ 周围固定倍数的 $d$ 级盒，形如 $q(l)=d^{-5/2}q_0((l-i)/d)$，$q_0$ 非负光滑且非零。可取支于 $|x-4e_1|_\infty<1/2$，在 $4e_1$ 正。记 $J_l=[x^l y^{4-l}] J(xF+yq)$。有
$$
 \begin{aligned}
        K&\asymp b_d^2,\qquad B(q,q)\asymp b_d^2,\\
        B(F,q)&\lesssim b_d^2\sqrt{d/R},\\
        0\le J_l&\lesssim b_d^2(d/R)^{l/2},\qquad 0\le l\le4 .
 \end{aligned}                                                       \tag{4}
$$
常数可依赖外窗及盒的几何。说明全部估计。

* 第一行的 $K$ 用[分离二荷核 (3)](../tensor/apply.md#结论)。对 $B(q,q)$，取实磁腿颜色 $e_1,e_3$，标记为 $e_1e_2^{\mathsf T}+e_2 e_1^{\mathsf T}$ 和 $e_2e_3^{\mathsf T}+e_3 e_2^{\mathsf T}$。由矩阵切口，按两腿次序分别读取时间先后，求和即给 $B(q,q)$。两个标记都在同一分块下反对角，二磁腿异色，故[分离磁链 (2)](../tensor/apply.md#结论)给严格正的极限，除固定规范外是 $G(i',j')(G*q_0)(i')(G*q_0)(j')$，$i'=0,\ |j'|_\infty=1$。位置和窗的取限可用[允许磁窗的分离估计](../offdiagonal/window.md#结论)，各分离紧区一致。$d$ 有界时只有有限种位移，指定有限路径给正下界。以单枚标记作同一计算即有 (1) 第一式。
* 第二行先设 $R/d\to\infty$。令 $U=z_i^2\bar z_j^2(\omega\cdot s_q)$。它支在 $d$ 级盒，均值为零，在六张距该盒有 $d$ 级间隙的坐标镜面上，反射范数至多 $C b_d^2$。确实镜射平方中四枚二荷互离，用[体积窗上界 (1)](../offdiagonal/window.md#结论)。两个普通腿中横向第三色只能互接，按正配对可用第一色互接的项上控，再把普通腿展开到同一平面。于是由[近反射传至远反射 (2)](../../continuity/prediction.md#结论)，对 $w\in\operatorname{supp}F$ 有
  $$
       |\langle U(\omega\cdot s_w)\rangle|\lesssim b_d^2\sqrt d/R .
  $$
  点端只需固定间隙反射范数。乘 $\|F\|_1\lesssim\sqrt R$ 即得。$R/d$ 有界时在 $d$ 级直接用两枚二荷及两枚体积窗的上界。
* 第三行在 $R/d\to\infty$ 且 $d\to\infty$ 时，按[任意固定数目的同号远腿 (1)](../arrival/remote.md#任意固定数目的同号远腿)，每枚 $F$ 腿在求和后只付 $C\sqrt R\,g_R/\sqrt{g_d}\lesssim\sqrt{d/R}$。这里先以 $i$ 为原点，两个尺度可各取相邻的二进尺度。$R/d$ 有界时用普通体积窗。$d$ 有界时对四枚同号正腿逐对上控，每枚 $F$ 与任一内点的配对为 $O(R^{-1/2})$。这些情形给统一常数，否则可取一列无界比再分上述情形。

## 取一个二元稳定极限

若 (1) 第二式失败，必有一列
$$
            L=B(F,F)/b_d^2,\qquad L/(d/R)\to\infty .
$$
在 (3) 以 $x/\sqrt L$ 代 $x$，整式除以 $b_d^2$。按 (4)，混合二次项和所有含 $x$ 的四次项均趋零，取进一步极限得非零实稳定多项式
$$
                    a_0-\tfrac12 x^2-a_1 y^2+a_2 y^4,
       \qquad a_0,a_1>0,\quad a_2\ge0 .
$$
这不可能。令 $y=-\epsilon$ 为固定负小数，取正的 $x$ 根。该根可在此处作为 $y$ 的解析函数，导数 $(-2a_1y+4a_2y^3)/x$ 严格为正。于是给 $y$ 加小的正虚部时，$x$ 也有正虚部，违背稳定性。故 (1) 第二式成立。$i=j$ 时用 $T_i^2\le T_i$ 和 $b_R\lesssim 1/R$ 即够。

## 命中

从 $A$ 中每个已取到的层选一点得 $A'$，写 $H=\sum_{i\in A'}T_i$。有 $\mathbb E H\gtrsim_\delta R b_R$。对于每个固定 $i$，距离在 $[l,2l)$ 的 $j\in A'$ 至多为 $4l+1$，因各层只有一点。故由 (1)
$$
       \mathbb E H^2
          \lesssim \sum_{l\le C'R,\ l\ {\rm 二进}}l^2 b_l^2
          \lesssim \sum_{h=0}^n c_{2^h}^2 .
$$
以 $\Pr(H>0)\ge (\mathbb E H)^2/\mathbb E H^2$ 得 (2)。只需在有限盒先固定 $R$ 与集合，再用一二阶估计，命中率可取热力学下极限。所有估计对确定集合一致。

若 $S_n=\sum_{h=0}^n c_{2^h}^2\to\infty$，则 $\sum_n c_{2^n}^2/S_n=\infty$，例如从 $1-c_{2^n}^2/S_n=S_{n-1}/S_n$ 直接看无穷乘积。这正是上面的不可和性。此处尚无命中率到原图四阶亏损的比较。
