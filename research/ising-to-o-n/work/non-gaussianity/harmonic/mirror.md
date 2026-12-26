# 直接在极点场下约束横向张量的单侧预测

**研究推导，待复核。** 在[内区分离磁核](point.md#结论)的三维最近邻零场单位球面、固定有限 $N\ge4$、偶周期磁化率端点、W 和可积二荷纪录下，沿同一正主磁窗加辅助实场 $tM$，$t^2\tau$ 在任一固定正紧区间。先热力学后格距，按所引的充分大有限偶周期逼近工作。以下不用横向二荷的增场单调性。取与主窗立方体 $D$ 中心面重合的一张坐标镜面，记反射为 $\theta$。格盒及主窗关于相应整面或半整面精确对称，允许格盒中心因取整而偏移有界格步。

## 结论

$e$ 为场轴，$a,n$ 为两根正交的横轴，$X^v_i=\sqrt2\,v\cdot s_i$，$M=X^e_f$。写 $x_i=i/R,\ \omega_i=R^{-3}$，全部测试窗光滑紧支在 $D$ 内。考虑真实带场律上读数
$$
   Y_R(w)=\sum_i\omega_i w(x_i) X^a_i/\sqrt g,\qquad
   D_R(w)=\sum_i\omega_i w(x_i)[(a\cdot s_i)^2-(n\cdot s_i)^2]/b .
$$
在任意联合聚点记为 $Y,D_{aa-nn}$。$Y$ 是核 $G$ 的实高斯场，$D_{aa-nn}$ 有二阶矩。定义
$$
       Z=D_{aa-nn}-\tfrac\alpha2{:Y^2:},\qquad
                    h(x)=G(x-\theta x).
$$
$\mathcal A_-$ 为严格负侧的 $Y,D_{aa-nn}$ 读数生成的资料。则对严格正侧任意非负光滑窗 $w$ 有
$$
   \boxed{\qquad
        \mathbb E[Z(w)\mid\mathcal A_-]
                   \le \tfrac\alpha2\int w(x)h(x)\,dx .
            \qquad}                                                 \tag{1}
$$
不要求联合聚点可分解为磁平方与独立余张量。关键是用原强场作辅助方向，避免另加一次大磁倾斜。

先说明所取聚点。对任意固定实内支磁窗，其格点权由主窗的固定倍支配，用[两正交磁轴的系数 (3)](../largefield/subwindow.md#两根磁轴的扇区)，取第一轴参数 $t^2/2$ 及另一轴任一固定复紧集内参数。含后一参数的所有项之和为 $O(\tau)$，第一轴的纯项和有统一正下界，故该磁窗仍有原来高斯极限，含全部固定矩。由实线性组合可同时保留有限多个窗。$D_R$ 的二阶矩由[二荷积分上界](energy.md#结论)控制。固定紧集上按一致范数取测试的可数稠密集即可选取联合极限。$G^2$ 局部可积，磁平方由通常的平滑后定心在二次均值定义。

## 真实镜面和预测方向

以 $\Pi$ 表中心整面和相对整面的自旋。若用半整面，在所有跨面边各加一个独立标准高斯向量 $U$，以 $e^{\sqrt{\beta_*}U\cdot(s_i+s_j)-\beta_*}$ 的积分表示该边权，$\Pi$ 改取这些共享高斯变量。两侧给定 $\Pi$ 独立且互为镜像。记 $\mu$ 为给定 $\Pi$ 的条件期望。任给严格负侧、不读 $n$ 方向符号的可测测试 $0\le A\le1$，及 $\Pi$ 可测的单位向量 $v_i\perp \mu s_i$，对正侧点 $i$ 仍有
$$
       \mathbb E_t[A\,\mu[(v_i\cdot s_i)^2]]
              \le \mathbb E_t[A\,\mu[(n\cdot s_i)^2]] .             \tag{2}
$$
确实[留下一根符号轴 (1)](../onset/reflection.md#留下一根符号轴)的证明不变。给定镜面，所有外场仍是实场，[一条直接路](../../continuity/real-wick.md#被标记的一条路)的协方差界允许这些场。对全图先固定 $n^\perp$ 的各坐标，纵场不含 $n$ 分量，该分量的符号展开仍逐项非负。半整面的高斯中介也先固定 $n^\perp$ 部分及 $n$ 分量绝对值，对 $n$ 分量的对称符号求和即可。保留两外腿在正开侧直接相连而未到中介的部分，按原证明恢复其它颜色，正是条件直接权乘 $A$ 的期望。

以下格点所属的正侧紧区离面及盒界均有固定正距。定义
$$
 \begin{gathered}
   m_i=\mu X_i^a/\sqrt g,\qquad u_i=\mu X_i^e/(t\sqrt g),\qquad
       p_i=V_0(i,f)/\sqrt g,\qquad p=GF,\\
   D_i=\mu[(a\cdot s_i)^2-(n\cdot s_i)^2]/b,\qquad
   B_i=\mu[X_i^e X_i^a]/(t b),\qquad
   J_i=\mu[(e\cdot s_i)^2-(n\cdot s_i)^2]/(t^2 b).
 \end{gathered}
$$
$F$ 是主磁窗极限。$p_i\to p(x_i)$ 一致，且有正上下界。事实上把距 $i$ 小于 $\delta R$ 的端点按 $g_r/g\lesssim(R/r)^\rho$ 去掉，余处由零场分离核的一致收敛与主窗二阶收敛得到，再送 $\delta\downarrow0$。

有如下估计，位置的平均均用 $\omega_i$，$\epsilon$ 可任意小，$c_1>0$ 固定，
$$
 \begin{gathered}
    \mathbb E_t[m_i m_j]=V_{i,\theta j}(0)/g+O(t^{-c_1}),\qquad
           \sum_i\omega_i\mathbb E_t|u_i-p_i|^2\lesssim t^{-2},\\
    \|D_i\|_2+\|B_i\|_2\lesssim_\epsilon t^\epsilon,\qquad
     \|J_i-b_i(t)/(2b)\|_2\lesssim_\epsilon t^{-1+\epsilon} .        \tag{3}
 \end{gathered}
$$
第一式由[镜像核 (3)](point.md#中心真平面的预测)，同理得 $D_i$ 的界，任意一对横轴都适用。由纵向连通协方差绝对值逐点不超过横向二点，见[实向量协方差 (1)](../../continuity/real-wick.md#被标记的一条路)，取 $j=\theta i$ 得 $\operatorname{Var}_t u_i\lesssim t^{-2}$。转动给 $\mathbb E_t u_i=V_t(i,f)/\sqrt g\in[0,p_i]$，上界也见[同号交错](../continuation/weight/middle.md#二荷插入的低次部分)的一枚标签情形。由主窗下界及单窗根乘积，
$$
       \sum_i\omega_i(p_i-\mathbb E_t u_i)\lesssim
             1-t^{-1}\langle M\rangle_t\lesssim t^2\tau^2\lesssim t^{-2}.
$$
这给 $u_i$ 的估计。

最后用[两次标记的接法](../larger/pair.md#有限图上按磁端接法分开)在镜像点 $j=\theta i$ 计算，右端核均在 $t$ 读取，
$$
      \mathbb E_t B_i^2=\frac{K_{ij}/t^2+l_{ij}}{2 b^2},\qquad
      \operatorname{Var}_t J_i=
          \frac{K_{ij}+t^2l_{ij}}{2t^4 b^2}
                       +\frac{W_{ij}-b_i(t)b_j(t)}{4b^2} .
$$
后一差非正，$\mathbb E_t J_i=b_i(t)/(2b)$。用[两处的逐点界 (1)](point.md#结论)即得 (3)。

## 带一枚预测的混合项

下证对任意实连续内支正侧窗 $w$，
$$
       \sum_i\omega_i w(x_i) m_i[B_i-\alpha p(x_i)m_i]
                                   \longrightarrow0\quad\text{于 }L^1 .       \tag{4}
$$
可把 $w$ 换成在共同紧集内一致逼近它的确定权。先不乘 $m_i$，则对固定光滑 $w$ 有二次均值收敛。确实[极点场的纵横预测](../largefield/row.md#在主窗上先读一条新桥)给
$$
       \sum_i\omega_i w(x_i) X_i^eX_i^a/(tb)
                     -\alpha Y_R(wp)\longrightarrow0
                                             \quad\text{于 }L^2.
$$
给定 $\Pi$ 作条件期望即可，窗分正负用光滑正包络作差。各项的二阶范数在有界窗上统一有界。对混合项，未条件化的协方差为 $(K_{ij}/t^2+l_{ij})/(2b^2)$，逐项非负且积分有界，用[二荷积分](energy.md#结论)和[双访极限](sharp.md#结论)即可。对 $m_i$ 用 (3)。故可以换成连续窗及一致逼近。

为乘回 $m_i$，取非负光滑紧支概率密度 $\psi$，$\psi_h(x)=h^{-3}\psi(x/h)$。本节 $h$ 仅指平滑半径。固定 $0<\delta<\min(c_1,4/9)/20$，置 $h=t^{-\delta}$，
$$
              m^h(x)=\sum_j \omega_j\psi_h(x-x_j)m_j .
$$
在略小的内支紧区，
$$
 \sup_i\|m_i-m^h(x_i)\|_2\lesssim t^{-\delta},\quad
 \sup_x\|m^h(x)\|_4\lesssim h^{-\rho/2},\quad
 \sup_{x,|\nu|\le2}\|\partial^\nu m^h(x)\|_2\lesssim1 .            \tag{5}
$$
第一式用 (3)，零场跨面核的一、二阶格差分分别为 $O(R^{-1}),O(R^{-2})$，故 $\|m_i-m_j\|_2^2\lesssim |x_i-x_j|^2+t^{-c_1}$。核的格上质量误差 $O((Rh)^{-1})$ 可吸收，因 $t\lesssim R^{9/4}$。第二式用条件 Jensen、横向单窗的四阶 Wick 上界及[非负测试的横向比较](strong.md#一张有限图上的比较)。横向四阶界可在固定纵向实场下用两个空轴的同号 Rayleigh，见[子窗亏损 (5)](../largefield/subwindow.md#同窗余场下的子窗亏损)。对应的零场方差由磁轴值增长至多为 $C h^{-\rho}$。

为证第三式，平方后用 (3)，误差至多 $C h^{-2|\nu|}t^{-c_1}$。零场跨面核在六个坐标上的任意固定阶 $k$ 格差分为 $O_k(R^{-k})$，由[混色点差分 (1)](../symmetric/chart.md#点上的界)。在两个平滑支撑的乘积内作总次数三的格上 Newton 展开，余项 $O(h^4)$，用从格盒一角逐坐标展开的公式即得。多项式在以 $x$ 为中心的物理坐标中系数有界。把任一单项式与 $\partial^\nu\psi_h$ 的格点和换成积分时，误差至多 $C h^{-|\nu|}/(Rh)$，积分本身由分部积分有界。余项付 $C h^{4-2|\nu|}$，证得 (5)。

由 (3)、(5) 及 Cauchy，在 (4) 最外的 $m_i$ 处换用 $m^h(x_i)$ 误差趋零。乘光滑截断使 $m^h$ 支在严格正侧并在 $w$ 的支撑保持原值，在固定大盒作周期 Fourier 展开，记系数为 $c_k$。按 (5)，$\mathbb E_t\sum_k(1+|k|)^4|c_k|^2\lesssim1$。把 $w$ 乘第 $k$ 个 Fourier 因子后和 $B_i-\alpha p(x_i)m_i$ 配对，所得 $r_k$ 满足 $\mathbb E_t|r_k|^2\to0$ 对每个固定 $k$，且在所有 $k$ 上有统一上界。因此
$$
       \mathbb E_t\left|\sum_k c_k r_k\right|
          \lesssim\left(\sum_k(1+|k|)^{-4}\mathbb E_t|r_k|^2\right)^{1/2}
                                    \longrightarrow0 .
$$
这就得到 (4)，无需在逐点磁预测上假设联合光滑性。

## 让纵向预测决定倾角

在位置与自旋的积测度 $\sum_i\omega_i\mathbb P_t$ 上，取好集合
$$
       E_i=\{|u_i-p_i|\le t^{-1/4},\ |m_i|\le t^{1/4}\}.
$$
由 (3) 补集总质量为 $O(t^{-1/2})$。在 $E_i$ 上取
$$
              v_i=\frac{a-r_i e}{\sqrt{1+r_i^2}},\qquad
                         r_i=\frac{m_i}{t u_i}.
$$
其它情形在 $a$ 和第四根颜色轴张成的平面内选一根垂直于 $\mu s_i$ 的单位向量，第四根轴取与 $a,n,e$ 都正交。两种选择合在一起用于 (2)。特别没有把依赖 $n$ 的符号的 $E_i$ 作为测试 $A$ 的一部分。

记 $L_i=\mu[(v_i\cdot s_i)^2-(n\cdot s_i)^2]/b$。在补集上由 (3) 及有限个固定横轴张量的线性张成，$L_i,D_i$ 的一次积分趋零。好集合上则精确有
$$
         D_i-L_i=
         \frac{r_i^2D_i+(m_i/u_i)B_i-(m_i/u_i)^2 J_i}{1+r_i^2}.
$$
这里 $r_i^2\lesssim t^{-3/2}$。按 (3)，在好集合的一次范数下可去掉分母和第一项，并把 $J_i$ 换成 $b_i(t)/(2b)$，因误差至多付 $C t^{1/2}t^{-1+\epsilon}$。由[同号交错](../duplicate/shift.md#用原场的磁根控制系数)及[一访上界](../duplicate/trace.md#主窗上的应用)，$0\le b_i(t)\le b_i(0)\lesssim b$。将 $u_i$ 换成 $p_i$ 的误差趋零，第二项用 $O(t^{-1/4})\|m_i\|_2\|B_i\|_2$，第三项用 $O(t^{-1/4})\mathbb E_t m_i^2$。

在这两个替换后的项里也可放开好集合。确实由 (5)，在所述积测度上
$$
        \|\mathbf1_{E_i^c}m_i\|_2
            \lesssim t^{-\delta}+t^{\rho\delta/2-1/8}
            \lesssim t^{-\delta}.
$$
因此与 (3) 的任意小幂相乘后仍趋零。再乘 $w(x_i)$ 求和，第二项由 (4) 的权 $w(x_i)/p_i$ 读出。第三项用[一访极限 (1)](sharp.md#结论)及 $\sup_i\mathbb E_t m_i^2\lesssim1$。得到
$$
    \sum_i\omega_i w(x_i)(D_i-L_i)
          -\frac\alpha2\sum_i\omega_i w(x_i)m_i^2
                    \longrightarrow0\qquad\text{于 }L^1 .
$$
结合 (2) 和两侧的条件独立，对全部上述负侧测试同时有
$$
      \boxed{\qquad
       \mathbb E_t[A D_R(w)]
         \le \frac\alpha2\sum_i\omega_i w(x_i)\mathbb E_t[A m_i^2]+o(1).
       \qquad}                                                       \tag{6}
$$

## 只在平滑磁窗上使用条件高斯律

先令 $A$ 是负侧有限个 $Y_R,D_R$ 的有界连续非负测试，至多为一，极限测试仍记为 $A$。对正侧固定的光滑紧支实窗 $\varphi$，令 $U=Y_R(\varphi)$，$U'$ 用镜像窗。两者给定 $\Pi$ 后为独立同分布，且联合收敛到中心高斯，有所有固定矩收敛。因此由[条件高斯律 (1)–(2)](../positive/mirror.md#一对条件独立样本)，
$$
   \mathbb E_t[A(\mu U)^2]=\mathbb E_t[A U^2]
        -[G(\varphi,\varphi)-G(\varphi,\theta\varphi)]\,\mathbb E_t A+o(1).
$$
这里只用了两侧独立样本的引理，允许初始律随 $R$ 变，亦允许 $A$ 还读负侧的张量。真实格上镜像与连续窗镜像的有界格步偏移在磁二阶范数下消失。

在 (6) 用固定小尺度 $\lambda>0$ 的 $\psi_\lambda(x-\cdot)$ 作 $\varphi$，把 $m_i$ 换成 $\mu Y_R(\psi_\lambda(x-\cdot))$，$x$ 在对应格胞。由 (3) 及 (5) 第一式的证明，平方后的加权误差上极限为 $O(\lambda)$。对固定 $\lambda$ 用上式，在 $x$ 积分，磁窗四阶矩有统一上界。送格距极限后，(6) 的右边至多
$$
   \frac\alpha2\int w(x)\left\{
      \mathbb E[A{:Y(\varphi)^2:}]
            +G(\varphi,\theta\varphi)\mathbb E A\right\}dx+O(\lambda).
$$
令 $\lambda\downarrow0$，第一项给 $\frac\alpha2\mathbb E[A{:Y^2:}(w)]$，第二项给 $\frac\alpha2\int w h\,\mathbb E A$。左边由 $D_R(w)$ 的二阶界直接收敛。移项后按有限测度延拓到 $\mathcal A_-$ 上的一般测试，得 (1)。

## 短距的两份平方

以中心面上一点为原点，缩小两侧空间窗，令 $r_j\downarrow0$，$c_j>0$，$G_j(x)=G(r_jx)/c_j$。按 $c_j^{1/2}$、$c_j$ 分别除磁场和张量，测试取 $r_j^{-3}w(\cdot/r_j)$。允许在原立方体的中心面上取多个中心的概率平均，中心和各窗须留在内区。若 $G_j$ 在正距紧集及 $L^2_{\rm loc}$ 下一起收敛到严格正的 $G_*$，则 (1) 对每个联合聚点成立，右端改用 $G_*(x-\theta x)$。这里要求张量的定标二阶矩有界，由[常数上界 (2)](sharp.md#结论)得到。磁平方用平滑定义，误差由局部平方收敛一致控制。精确地，两份中心化高斯平方的混合二点是交叉协方差平方的两倍，三项展开二次误差，任一固定平滑下用 $L^2_{\rm loc}$ 收敛，再去平滑即可。对每个有限测试族先在格距极限使用 (1)，再取短距极限，不需要斜面对称性或中心的平移不变性。

特别地，若在两个严格分侧的开集，横向张量及磁场的联合律为
$$
       Y=Y_1,\qquad D_{aa-nn}
                =\frac\alpha2\sum_{j=1}^2({:Y_j^2:}-{:N_j^2:}),
$$
其中四个场独立且同为核 $G_*$ 的实高斯场，则 $Z=\alpha({:Y_2^2:}-{:N_1^2:}-{:N_2^2:})/2$。取负侧非负非零光滑测试窗 $v$，在 (1) 以 $e^{q Z(v)}$ 的有界截断为测试。记 $H=\sqrt v G_*\sqrt v$，$g_x(y)=\sqrt{v(y)}G_*(x-y)$。对 $0<q<1/(\alpha\|H\|)$，截断放开合法，可用稍大指数及高斯平方矩。按[高斯平方的有向倾斜](../onset/reflection.md#反侧的指数倾斜)，
$$
 \frac{\mathbb E[Z(w)e^{qZ(v)}]}{\mathbb E e^{qZ(v)}}
       =\frac{\alpha^2 q}2\int w(x)
          \big[(g_x,(I-\alpha q H)^{-1}g_x)
                +2(g_x,(I+\alpha q H)^{-1}g_x)\big]dx .
$$
任取非负非零的正侧窗 $w$，右边在剂量上端发散，因为 $g_x$ 与一根非负顶特征函数内积严格为正。与 (1) 的固定上界矛盾。故只要上述联合律成立，某个**有界连续的有限负侧测试**已经给出矛盾。事实上先截断指数，再在 $Z(v)$ 中以固定平滑和有限求积逼近磁平方，使用二次均值和 (1) 左端的一次可积性即可。本页没有把按旧桥筛选后的双副本律直接当作这份联合律。
