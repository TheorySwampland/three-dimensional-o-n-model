# 只检验一对固定源的首零点速度

## 隔开的两条真键

固定整数 $N\ge2$ 及任意 $J_*>0$。单位球面零场铁磁图的点积记作 $C_{ij}$，均值记作 $g_{ij}$。对非负非零实源 $f$ 取
$$
 Z_f(t)=\left\langle\exp(\mathrm i t\textstyle\sum_i f_i X_i)\right\rangle,
 \qquad X_i=s_i^1 .
$$
由[锥管无零性](../continuity/cone-source.md)，其根都在实轴上。记首个正根为 $\rho_f$。下文的源都接近单点，首根存在且为单根也会独立给出。用以下无量纲的速度，
$$
       h_i=-\partial_{f_i}\log\rho_f,\qquad
       v_{cd}=\partial_{J_{cd}}\log\rho_f .
$$
对不在源上的点也可以求导，取单根的隐函数分支。按齐次性 $\sum f_i h_i=1$。

有只依赖于 $N,J_*$ 的数 $\delta_*>0$，对任意**固定** $0<\delta\le\delta_*$，以下条件足以推出[任意图两键协方差的锐绝对值比较](amplification.md#等价定理)。

* 对每张[定宽最近邻长条](amplification.md#在三维定宽长条上实现)，左右两端各固定一条强度 $J_*$ 的真键 $ab,cd$。只在左端作一次固定的双点试验，
  $$
              f=\mathbf1_a+\delta\mathbf1_b .
  $$
  当同一单元的重复数 $k\to\infty$ 时，要求
  $$
       \boxed{\qquad
           \limsup_k\left(\frac{[v_{cd}]_+}{h_c h_d}\right)^{1/k}
                                       \le1 .
             \qquad}                                                \tag{1}
  $$
  零分母时按比值零处理。宽度和各边强度可依赖于这张长条，但不能随 $k$ 改变。

也可以只要求在这些图上 $v_{cd}\le0$。这里的 (1) 未经证明。下文说明，若存在任意大小的球面图违反两窗口径向锐上界，则 (1) 必有一张固定长条的严格指数违例。特别不必在同一张长条上用趋零的源比值。与已知的[负部检验](path-split.md#只需负部的单侧检验)相比，(1) 只读首个虚磁场零点对外场方向和远处边强的响应。

## 单点附近

写 $B_N(t)=\int\exp(\mathrm i t s^1)d\omega(s)$，首个正根为 $\lambda$。它是常数乘 $t^{1-N/2}J_{N/2-1}(t)$，$\lambda$ 为单根。按旋转，左端的实际试验等于
$$
      Z_f(t)=\left\langle B_N\left(t\sqrt{1+2\delta C_{ab}+\delta^2}\right)
                      \right\rangle .
$$
在任何给定的实紧区间上包括任意固定阶导数，右侧一致为
$B_N(t)+\delta g_{ab}t B_N'(t)+O_N(\delta^2)$。取 $\delta$ 充分小，$Z_f$ 在 $\lambda$ 左侧的固定小邻域以前为正，在该邻域严格递减且穿零。因此首根存在且单，且
$$
           \rho_f=\lambda(1-\delta g_{ab})+O_N(\delta^2),\qquad
           v_{cd}=-\delta\operatorname{Cov}(C_{ab},C_{cd})+O_N(\delta^2).
                                                                        \tag{2}
$$
后一式来自隐函数求导及 $|C_{cd}|\le1$。所以允许 $\delta\downarrow0$ 时，所有图上 $v_{cd}/\delta$ 的极限非正，正好等价于相应两键非负相关。(2) 的余项只是绝对误差，单靠它不能在 $k$ 增大时固定 $\delta$。

还有全图一致的比较
$$
                    c g_{ia}\le h_i\le C g_{ia}                      \tag{3}
$$
其中常数只依赖 $N,J_*$。事实上隐函数给
$$
 h_i=\frac{\langle X_i\sin(\rho_f(X_a+\delta X_b))\rangle}
           {\langle (X_a+\delta X_b)\sin(\rho_f(X_a+\delta X_b))\rangle}.
$$
分母一致为 $-B_N'(\lambda)+O_N(\delta)$。分子在 $\delta=0$ 时是 $-B_N'(\lambda)g_{ia}$。用正弦的和角公式，变化至多 $C_N\delta(g_{ia}+g_{ib})$。具体地，给定各点除 $X$ 符号外的投影，符号二点非负。含 $\sin(\rho_f X_a)$ 的项相对原项的系数差以 $C_N\delta |X_a|$ 为界，含 $\sin(\rho_f\delta X_b)$ 的项以 $C_N\delta|X_b|$ 为界，保留符号二点后平均即得所需界。由[单点传递和单边下界](pin.md)，$g_{ia}\ge g_{ib}g_{ba}$ 且 $g_{ba}\ge c(N,J_*)>0$，故调小 $\delta_*$ 后得 (3)。

## 固定源比值

反设径向锐上界有严格违例。照[负部放大](path-split.md#只需负部的单侧检验)，选定正的违例单元和一个带负响应的扩大左端块。记左端真键 $H=C_{ab}$，设 $R$ 为扩大左端块连接第一份单元时所用的向量，其中
$$
                             \operatorname{Cov}_L(H,|R|^2)<0
$$
在未连接第一份单元时成立。这里必须略加强该条件。对 $\lambda$ 的一个固定小邻域 $I$ 和任意固定 $0<\delta\le\delta_*$，可使
$$
          \operatorname{Cov}_L\left(
             B_N(t\sqrt{1+2\delta H+\delta^2}),|R|^2\right)>0
                                      \quad(t\in I).                  \tag{4}
$$
确实原左端只有两个点，向量 $U=s_a+s_b$，$|U|^2=2+2H$。$B_N(t\sqrt{1+2\delta H+\delta^2})$ 是 $H$ 的严格递减函数，因为 $I,\delta_*$ 可只按 $N$ 取到使所有自变量都在 $B_N'<0$ 的区间内。它与 $|U|^2$ 的协方差严格负，在 $t\in I$ 的闭区间上一致离开零。再取原负响应块的两个端口 $U_-,V_-$，以 $\epsilon_0 U\cdot U_-$ 连到左端，$R=V_-$。与所引证明相同，(4) 的首项是上述严格负值乘
$$
      \frac{\epsilon_0^2}{2N}\operatorname{Cov}_-(|U_-|^2,|V_-|^2)<0
$$
，故为两个负数之积。余项 $O(\epsilon_0^4)$ 在 $I$ 上一致，故可取固定 $\epsilon_0$ 得 (4)。

现在对原[转移证明 (4)–(9)](amplification.md#两个转移算子)，只把左端测试换成 (4) 中 $H$ 的函数。其 $l_1$ 仍以 $\epsilon^2 |S|^2$ 开始，系数是 (4) 的左侧除以 $2N$，与右端的系数同为严格正。于是有 $q>0$、$0<p<\sqrt q$、$c>0$，使充分大 $k$ 下
$$
 \inf_{t\in I}\operatorname{Cov}\left(
           B_N(t\sqrt{1+2\delta H+\delta^2}),C_{cd}\right)\ge c q^k,
       \qquad \max(g_{ac},g_{ad})\le C p^k .                           \tag{5}
$$
这里 $q$ 是次标量根除以首根，$p$ 严格大于奇部分的相应谱半径比。先取小的固定单元连接强度，后取大的固定克隆强度，均可保留 (5)。一致性来自左端函数对 $t$ 连续且在紧集上一致有界。谱余项的算子范数界不含 $t$，克隆逼近时也可先取有限网再由等度连续性恢复整个 $I$。

由单点附近的估计，实际的 $\rho_f$ 始终在 $I$ 内。再用隐函数，
$$
       v_{cd}=\frac{\operatorname{Cov}\left(
             B_N(\rho_f\sqrt{1+2\delta H+\delta^2}),C_{cd}\right)}
                      {-\rho_f Z_f'(\rho_f)} .
$$
分母上下有固定正界。代入 (3)、(5) 得 (1) 的上极限至少为 $q/p^2>1$。若径向锐绝对值界只有负向严格违例，先用[正向重复](amplification.md#一个单向检验也足够)得到正侧的严格违例，再照此办理。

## 首根处只读横向两点

现在把 (1) 的正部换为负部也同样充分。此时只用[正侧放大](amplification.md#一个单向检验也足够)的严格正向违例单元，左端仍用一个孤立的二点块。由于 $B_N(t\sqrt{1+2\delta H+\delta^2})$ 对 $H$ 严格递减，其与 $|U|^2$ 的左端协方差严格负。故 (5) 中的首式换成上确界不超过 $-cq^k$，其余步骤不变。

取 $Y$ 为垂直于 $X$ 的任一分量。首根处的横向两点是一个不除以配分的读数
$$
             T_{cd}=\langle Y_cY_d\cos(\rho_f X_f)\rangle,\qquad
                         X_f=X_a+\delta X_b .
$$
有
$$
      |(-\rho_f Z_f'(\rho_f))v_{cd}-N T_{cd}|\le C h_c h_d .         \tag{6}
$$
确实，左侧等于 $|\langle(X_cX_d-Y_cY_d)\cos(\rho_f X_f)\rangle|$。在实轴场的幂级数中，每个
$\langle(X_cX_d-Y_cY_d)X_f^{2m}\rangle$ 非负。按球面偶矩配对展开，$Y_c,Y_d$ 只能互连，将它们改为 $X$ 后还可分别接到场源。于是所求量至多为
$$
 \langle(X_cX_d-Y_cY_d)e^{\rho_f X_f}\rangle
        \le\langle e^{\rho_f X_f}\rangle\,m_c(\rho_f)m_d(\rho_f),
$$
其中 $m_c(t)$ 是实场 $t f$ 中的纵向均值。不等式由[协方差支配](../ising-ii/lorentz.md)及[圆周版本](../ising-ii/signed.md)。给定除 $X$ 符号外的投影，展开 $\sinh(\rho_f X_f)$ 的和角公式，和 (3) 同样得到 $m_c(\rho_f)\le C g_{ac}$，用到 $\sum f_i$ 有固定上界。对 $d$ 同理，得 (6)。

所以 (1) 上述负部版本等价于只要求 $[-T_{cd}]_+/(h_c h_d)$ 不按指数增长。特别地，若在所有这些长条的指定源首根处有 $T_{cd}\ge0$，则任意有限图的两键锐绝对值界成立。这里不需在首根以前的整个区间假定横向核具有单调性。

## 同步削弱下的一个充分条件

给定一张图，在每点取 $0\le p_i\le1$，将耦合变为 $p_i p_j J_{ij}$，同时将源变为 $p_i f_i$。所得特征函数记作 $Z_{f,p}(t)$。若不穿零，首根约定为无穷大。则有
$$
  T_{cd}=\int Z_{f,p}(\rho_f)\,\Gamma_{cd}(dp),\qquad
            \Gamma_{cd}\ge0,\qquad \|\Gamma_{cd}\|=g_{cd}/N .          \tag{7}
$$
这里 $\Gamma_{cd}$ 来自原零场图，与 $f$ 无关。

为明确复场下的使用，以 $Z(p,t)$ 表示上述削弱的未归一配分，$H(p,t)$ 表示其指数，用 $A_i(p,t)$ 表示未归一的 $p_i p_d Y_iY_d$ 插入。令 $p^{i,s}$ 只将 $p_i$ 改为 $\sqrt s\,p_i$。有
$$
 A_i(p,t)=\frac{p_i^2}2\int_0^1 s^{N/2-1}
     \left[\mathbf1_{i=d}Z(p^{i,s},t)
                   +\sum_j J_{ij} A_j(p^{i,s},t)\right]ds .          \tag{8}
$$
事实上在边和源的幂级数中，从 $i$ 的 $Y$ 腿出发，它在本点要么与 $d=i$ 的标记配对，要么接到一条 $Y$ 边。源只有 $X$ 腿。在本点取走该对后若还剩 $2k$ 腿，偶矩中需补 $1/(N+2k)$，正由积分给出。本点仍留着的 $d$ 腿也计入 $2k$。经过一条边时，删去所选边副本的阶乘变化抵消选择数。

从 $p=\mathbf1,i=c$ 迭代 (8)，保留终止项，一切系数都非负。长度为 $n$ 的尾项在固定有限图和实 $t$ 下一致趋零。若一路在点 $x$ 出发 $m_x$ 次，乘积中的 $p_x^2$ 及积分给出 $\prod_{k=0}^{m_x-1}(N+2k)^{-1}\le1/m_x!$。又 $\prod_x m_x!^{-1}\le |V|^n/n!$，边权和路径选择至多指数增长，末项由实零场的有界权控制。将每个终止配分写成 $Z(p,0)Z_{f,p}(t)$，再除以原零场配分，得 (7)。总质量在 $t=0$ 读取。

因此，一项充分条件是各条带上 $\rho_{f,p}\ge\rho_f$ 对 (7) 的几乎每份削弱成立。甚至只须
$$
       \int(\rho_f-\rho_{f,p})_+\,\Gamma_{cd}(dp)
                    \le e^{o(k)}h_c h_d .                            \tag{9}
$$
确实 $|Z_{f,p}'(t)|\le1+\delta$，故 (9) 控制 $T_{cd}$ 的负部。若 $p_a\le1-C_N\delta$，以足够大常数取 $C_N$，该项自动为零。因 $p_a+\delta p_b\le\lambda/\rho_f$，在 $0\le t<\rho_f$ 时对方向先平均，$B_N(t|p_a s_a+\delta p_b s_b|)$ 严格正。尚未在余下削弱中证明 (9)。
