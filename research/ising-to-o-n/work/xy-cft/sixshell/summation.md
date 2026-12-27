# 任意物理荷下只检验一个最高矩的稀有尾

**条件推导，待复核。** 取任一磁聚点 $Q$，使用[正参照](../arrival/reference.md)与[实际轴](exit.md#输入)的共同通道。记 $x_i=(q_i-p(0))\mathbf X$，$u_i=x_{i+1}-x_i$。$N$ 是[主化重数总和的最大值](divide.md#输入和结论)，$z_i$ 取该处与 $x_i$ 相伴的实零点。若 $h\equiv0$，置 $N=1$，$f=0$，$z_i=x_i$。磁三次簇为空时各向量为空，按照 $f=0$ 理解。只在 $Q$ 的优先规则邻域内选取这些量。$p_i=p(z_i)$ 在下文作一整个窗口的同一参照。

## 充分的单一输入

固定 $\rho\ge2$，$N<\rho\le N+1$，$a\ge4$，置
$$
          D_i=d_{\rho,a}(q_i,p_i),\qquad L=\log(e/d).
$$
考虑 $i\to\infty,d\downarrow0$ 的窗口列。要求每个固定倍数 $L$ 范围中，磁律一致趋于 $Q$，到实际规则边界、重启端的步数及 $t_i^\xi$ 除以 $L$ 均趋于无穷。在所需的充分大固定倍窗口内，还要求
$$
                  d_{\rho,a}(q_{i+j},p_i)\le d e^{\lambda|j|}
$$
以某个充分小的**固定**正折扣 $\lambda$ 成立。下面只须在这样的窗口列上有
$$
             \boxed{\qquad D_i\le C|x_i-z_i|+o(d). \qquad}        \tag{1}
$$
等价用途上，可只给[实际端双重阈值 (3)、(6)](excess.md#只留下一个方向)的上盖 $o(d^\rho)$，或该页的[二阶余项严格改进](excess.md#可只检验二阶余项)。$o(d^\rho)$ 在有上盖的窗口内应用，窗口的放大倍数均可先选。只需一次，在一个大于 $N$ 的固定 $\rho$ 上。若 $h=0$，只须在 $\rho=2$ 上。

**结论。** (1) 蕴含全列磁场标度极限唯一 W。无须另测磁柱对完整散度速度的下界。以下 (1) 是唯一另加的输入。

## 对同一份参照取折扣峰

缩小 $Q$ 的一个邻域 $U$，使闭包严格在优先规则域内，每份磁聚点都有[同一报告的单射性](../relative/step.md#在同一邻域重启)。取晚期门槛 $i_0$，置
$$
 \begin{split}
       m_i&=\min\{t_i^\xi,\,
          \operatorname{dist}_{\mathbb Z}(i,
                  \{j:j<i_0\text{ 或磁律不在 }U\})\},\\
       A_i&=\max\{D_i,|f(x_i)|^{1/N}\}\qquad(m_i>0).
 \end{split}
$$
取 $0<\xi\le1$，按所需的真实余量可再取小。$m_i$ 有共同 Lipschitz 常数。$A_i$ 可以一致有界，并且沿趋于 $Q$ 的晚期列趋零，因 $q_i,p_i$ 在每个固定盒都趋于 $p(0)$，大盒直接用权。对一盒的混合距离，逐原子同
$\|\sqrt[\rho]{q}-\sqrt[\rho]{p}\|_{\ell^\rho}$
相当，常数只依赖 $\rho$。这个根距离满足三角不等式且在同一通道下不增，后者按给定输出的输入联合向量用范数的反三角不等式。故如[实际同规则步 (3)](exit.md#一步和一段)，在 $[i,i+j]$ 的整段内
$$
   d_{\rho,a}(q_{i+j},p_i)\le C\left(D_i+
        \sum_{\min(i,i+j)\le l<\max(i,i+j)}D_l\right).              \tag{2}
$$
此处用 $K_*p_l=p_l$ 和前像半宽至多 $b(r+1)$。三角不等式先对同一根距离连续使用，在两端各换一次常数，不会出现常数的 $|j|$ 次方。

要证对于任意充分小的固定 $\varepsilon>0$，有一份 $U,i_0$ 和 $C,c>0$ 使
$$
 \boxed{\qquad
   D_i^N\le C|f(x_i)|+C e^{-c m_i},\qquad
   |u_i-f(x_i)|\le\varepsilon |f(x_i)|+C e^{-c m_i}
                                \quad (m_i>0).
       \qquad}                                                     \tag{3}
$$
足以考察 $U$ 缩到 $Q$、$i_0\to\infty$、$A_i>0$ 且
$$
                 m_i/\log(e/A_i)\longrightarrow\infty .
$$
确实否则可取 $m_i\le C_0\log(e/A_i)$，由 $|u_i|\le C D_i$ 和 $|f(x_i)|\le A_i^N$ 两式均由指数项给出。等价地，若不能在充分大 $C_0$ 以上得到所需固定倍数的界，则取 $C_0\to\infty$ 的反例列。$A_i=0$ 的单步传递也已给结论。

在上述列上取
$$
        \bar A_i=\max_{m_l>0}e^{-\lambda|l-i|} A_l
                    =e^{-\lambda|k-i|} A_k .
$$
$\lambda$ 预先小到 (1) 和[高阶步](../extended/model.md#结论)均可用。由于 $|k-i|\le C_\lambda\log(e/A_i)$，$k$ 的两向余量除以 $\log(e/A_k)$ 仍趋无穷。以 $k$ 为心有 $A_{k+j}\le A_k e^{\lambda|j|}$。对任意固定的 $l$，以 $k+l$ 为心在 (2) 求和，得到所需输入 $d=C_\lambda e^{\lambda|l|}A_k$。特别各固定倍窗口在 $U$ 内，而到优先规则边界的余量也足够。若 $\lambda$ 需为不同结论取不同上限，可统一取较小者。

在峰心 $k$ 用 (1)，按 $|x_k-z_k|\le C|f(x_k)|^{1/N}$ 得
$$
              |f(x_k)|\ge c_* A_k^N,\qquad c_*>0 .                 \tag{4}
$$
若 $f=0$，这已经矛盾。因此后一种情形只有指数项。对任意固定的 $l$，由[主化比较 (3)](divide.md#输入和结论)，选 $\rho-\epsilon>N$，有
$$
             u_{k+l}=f(x_{k+l})+o_l(A_k^N).
$$
因为 $A_{k+l}\le e^{\lambda |l|}A_k$。$Df(0)=0$，所以每个固定 $l$ 都满足
$$
              f(x_{k+l})=f(x_k)+o_l(A_k^N).
$$
若 $|k-i|$ 无界，在发散子列上向 $i$ 的方向走固定 $l$ 步，峰的定义给 $A_{k+l}\le e^{-\lambda|l|}A_k$。取 $e^{-\lambda N |l|}<c_*/2$ 即与 (4) 矛盾。故 $k-i$ 有界，在 $i$ 本身得到 $D_i^N\le C|f(x_i)|$ 和 $u_i=f(x_i)+o(|f(x_i)|)$。反例列方法给 (3)。

## 解析原函数和两端

$h\not\equiv0$ 时用[解析配对的弱原函数 (4)](../arrival/select.md#解析配对给长度)，记其为 $V$，$G$ 为正定矩阵，$\delta=1/N$。有 $|V|\le C|f|^{1+\delta}$，且沿小线段 $[x,x+v]$
$$
         V(x+v)-V(x)=(Gf)(x)\cdot v+
                             o(1)(|f(x)|+|v|)|v| .
$$
取 $\mathcal H(x)=\operatorname{sgn}(V(x))|V(x)|^{\delta/(1+\delta)}$。记 $e_i=C e^{-c m_i}$，在 $e_i\le\varepsilon|f(x_i)|$ 的位置，(3) 给 $V$ 的增量至少为 $c'|f(x_i)|^2$，两端 $|\mathcal H|\le C'|f(x_i)|^\delta$，故 $\mathcal H$ 的增量至少为 $c''|f(x_i)|$。在其余位置 $|f(x_i)|+|u_i|\le C_\varepsilon e_i$，两端 $|\mathcal H|\le C_\varepsilon e_i^\delta$。缩小 $U$ 保证小线段都在原函数域内，得
$$
       |u_i|\le C\big(\mathcal H(x_{i+1})-\mathcal H(x_i)\big)
                                                 +C'e^{-c' m_i}.     \tag{5}
$$
若 $f=0$ 直接用 (3) 和 $\mathcal H=0$。

与一次永远留在 $U$ 不同，首次穿出的两端可能距 $U^c$ 只有一格。说明如何取极限。对任一趋于 $Q$ 的晚期起点 $l$，如有第一次离开点 $r$，则 $r-l\to\infty$。取子列使终点的磁律趋于 $P\in\overline U\setminus U$。任意固定 $M$ 步以前的磁律也趋于 $P$，$q_{r-M}\to q_P$，且 $u_{r-M}\to0$，均由[有界时移与报告重启](exit.md#排除反复穿出)得到。$m_{r-M}\ge M$ 最终成立。于是以 $x_P=(q_P-p(0))\mathbf X$ 代入 (3)，有
$$
          (1-\varepsilon)|f(x_P)|\le C e^{-cM}.
$$
送 $M$ 到无穷取得 $f(x_P)=0$。同时 $D_{r-M}^N$ 的上极限至多 $C e^{-cM}$，$|x_{r-M}-z_{r-M}|\to0$。故 $q_P=p(x_P)$，用固定柱连续性和 $M\to\infty$ 即可。这里无需先知道整片聚点的柱都在 $S$。

对 (5) 从 $l+M$ 求和到 $r-M-1$。两端 $\mathcal H$ 的极限都是零，指数项的和至多 $C e^{-c'M}$ 加 $\sum_{i\ge l} C e^{-c't_i^\xi}$，因为 $m_i\ge\min(i-l+1,r-i,t_i^\xi)$。故 $|x_P|\le C e^{-c'M}$，再送 $M\to\infty$ 得 $x_P=0$。继而 $q_P=p(0)$，与单射矛盾。对每只更小的开邻域可按同样论证排除首次穿出，其中 (3) 的右侧尾只增大。由 $Q$ 是聚点和有界时移不变即得 W。
