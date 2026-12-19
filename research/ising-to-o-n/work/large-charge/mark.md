# 标记开路的一步与中段直接切割

考虑三维最近邻铁磁 XY 模型，取 $\beta=\beta_\chi$，侧面自由。原柱的横截面为 $B_R=[-4R,4R]^2$，长 $L=2R+2$，两端分别固定为角 $0,\varphi$。记 $T=\mathcal T_R=-(\log Z_R)''(0)$，设 $R$ 是纪录半径，即 $\mathcal T_j\le T$ 对 $1\le j\le R$。令 $W_r$ 为立方体 $[-r,r]^3$ 外全固定为零角的中心磁化，以下取
$$
 W=W_{\lfloor R/8\rfloor},\qquad X_R=\sum_{|x|_\infty\le R}G(x),
$$
其中 $G$ 是原全格零场自由态的点积。单步边集 $\mathscr E$ 含一层的横边和通往下一层的时间边。对每类边独立指定 $0\le\Delta_e\le\beta$，沿时间重复 $J_e=\beta-\Delta_e$。记 $t_n(J)$ 为同一截面、长度 $n$、相同端面条件的曲率。$E_q(J)$ 用这些真实边权构造的层传递算子在整体荷 $q$ 和中性扇区的范数之比的负对数，横边在输入输出层各占半权。

## 直接切割

存在仅依赖临界模型的 $c,C>0$，对充分大的纪录半径及 $n=2\lfloor R/2\rfloor$，有
$$
 \boxed{\quad
 (T-t_n(J))_+ \le C R W^2\sum_{e\in\mathscr E}\Delta_e .
 \quad}                                                              \tag{1}
$$
这里左侧指 $(T-t_n(J))_+$，并未声称较短的柱必有较小曲率。特别地有
$$
 \boxed{\quad
 \sum_e\Delta_e\le c\frac{T}{R W^2}
 \quad\Longrightarrow\quad
 t_n(J)\ge T/2,\qquad
 R E_q(J)\le C q\quad(1\le q\le\lfloor T\rfloor).
 \quad}                                                              \tag{2}
$$
按[全体积一臂估计](../os/vector/twist.md)和纪录条件，$W^2\le C T X_R/R^3$。故只要求总减量至多 $c'R^2/X_R$ 即可，位置任意。这在固定小系数下消去了[平滑插值 (1)](taper.md)中的额外 $\sqrt T$ 截断。对更大的固定系数可与该页原界取优。

若另有横向二阶矩体积 $Q(h)=hM(h)\xi(h)^3$ 在零附近有界，定义见[正场体积](volume.md)，则由[混合扭角](arm.md)有
$$
 W^2\le\frac C R\left(\frac{T}{\log^2(2+T)}\right)^{1/3}.                \tag{3}
$$
因此每层可在任意位置**完全删除**至多 $c'[T\log(2+T)]^{2/3}$ 条边。这一结论不要求删边相邻，适用于横边和时间边。常数此时可依赖 $Q$ 的上界。对少数连通长切口可另用[分柱法](partition.md)。

## 有限图的一步估计

在任意有限自由图给两个非负标签场 $u,v$，另允许非负背景 $w$。置 $b=u+v+w$，横向核 $K_b(i,j)=\langle\sin\theta_i\sin\theta_j\rangle_b$，$U=K_bu$，$V=K_bv$，$m_i(v)$ 为仅有场 $v$ 的纵向磁化。普通边 $ij$ 的强度记为 $J_{ij}$。则
$$
 \boxed{\quad
 \partial_{J_{ij}}(u^\mathsf T K_b v)
 \le U_i m_j(v)+U_j m_i(v)
 \le m_i(u)m_j(v)+m_j(u)m_i(v).
 \quad}                                                              \tag{4}
$$
交换 $u,v$ 也成立。若 $w=0$，左边还非负，由[相位单调性](../lee/phase/rayleigh.md)。有背景时不需要导数符号。

为证 (4)，按[横向递推 (1)](../lee/phase/stop.md)从 $u$ 出发读终点 $v$。初始 $p_x=1$，现有边强度和场为 $p_xp_y J_{xy},p_x b_x$，其中 $0\le p_x\le1$。在 $i$ 出发时将 $p_i$ 乘 $\sqrt s$ 得 $p'$，配分比记为 $D(p,i,s)$。令 $K_p$ 为此处削弱参数 $p$ 下、原场为 $b$ 的横向核。对终点读数 $f\ge0$，
$$
 U_f(p,i)=\sum_y K_p(i,y)p_y f_y
 =\frac12\int_0^1 p_i D(p,i,s)
 \left[f_i+\sum_{j\sim i} J_{ij}p_j U_f(p',j)\right]ds .
$$
迭代得非负路权。每个配分比随原耦合 $J_{ij}$ 增大而不增，因为其对数导数是削弱后和削弱前的点积乘相应端点参数之差，应用 Ginibre。因而求上导数时只需对各步显式边因子求导。严格说可先从正的 $J_{ij}$ 作向下差商，用原路权乘该边经过次数除以 $J_{ij}$ 作上界。该和由下述计算有限。有限图的积分解析性使导数存在，零耦合处取连续极限。

标记一次从 $i$ 到 $j$ 的经过。除去 $J_{ij}$ 后，此步的贡献为
$$
 \frac12\int_0^1 p_i D(p,i,s)\,p_j U_v(p',j)\,ds .
$$
由横向核随场下降、Ward 恒等式以及磁化的耦合单调性，
$U_v(p',j)\le m_{p',j}(v)\le m_j(v)$。余下的因子恰是在 $i$ 读单位终点的立即停止权。对所有到达此步的前段求和，得到 $U_i m_j(v)$ 的上界。这里按每次经过分别标记，计入一切折返。反向经过给第二项。再用 $U_i\le m_i(u)$ 即证 (4)。这也说明为何不需要带场横向核对普通边的逐项单调性。

## 先减中段，再固定两个新面

在原长柱取
$$
 a=\lfloor(L-n)/2\rfloor,\qquad I=[a,a+n]\times B_R .
$$
只减弱两端都在 $I$ 的边，暂不改变两端标签。删去原固定层后，剩下的场是第 $1,L-1$ 层的 $u,v$，强度各 $\beta$，曲率等于 $u^\mathsf T K_{u+v}v$。在 $I$ 上，单侧磁化 $m_i(u),m_i(v)$ 均至多 $W$。确实，以 $i$ 为中心补足半径 $\lfloor R/8\rfloor$ 的立方体，将盒外全锁到该标签，所有原源均在盒外。增边、增场和固定均用 Ginibre，侧壁缺点可补入。由 (4) 沿减弱线段积分，曲率至多损失
$2(n+1)W^2\sum_e\Delta_e$。

现在把 $a,a+n$ 两层分别全锁定到原左右标签。按相位单调性，曲率只会增加。外侧两段各只见一个标签，配分不依赖相对角。故锁定后的曲率正是 $t_n(J)$。固定面内边的全权与半权差是与角无关的常数。由此得 (1)。这一步保留了曲率本身，免去切口的中性配分误差。

## 从短柱取原传递谱

只须 $t_n(J)\ge T/2$。由增边和[短柱分片](../lee/spectrum.md)，$t_{n/2}(J)\le CT$。这里 $n\asymp R$，每个端面用半径 $\lfloor R/128\rfloor$ 的有界多片覆盖，另一端在各片四倍盒外，故分片后均可用纪录性。先取各 $J_e>0$。由[虚角比较 (4)](proof.md)，若 $(n/2)d_j(J)\ge A$，则
$$
 t_n(J)\le\frac A{4\log\cosh(A/2)}(j-1)
       +\frac{2\log2}{4\log\cosh(A/2)}t_{n/2}(J),
 \qquad d_j=E_j-E_{j-1}.
$$
固定 $A$ 充分大，继而取 $c_1>0$ 充分小，得 $d_j(J)\le C/R$ 对 $j-1\le c_1 T$ 成立。从 $j_0=\lfloor c_1 T\rfloor+1$ 起用[整数倍平方界 (11)](mass.md)，
$E_{k j_0}\le k^2 E_{j_0}$，并用正荷能量不减。对 $j_0<q\le T$ 只需 $k=\lceil q/j_0\rceil\le 1+1/c_1$，得 (2)。最后将零耦合由正耦合从上逼近。曲率随之不减，核按范数连续且中性首值严格为正，所得扇区下界传到极限。

临界性用于代入 $X_R$ 和 (3)。前者由半径 $\lfloor R/40\rfloor$ 的一臂比较得到。后者在同一半径 $r$ 取 $r^3 h_* M(h_*)=\mathcal T_r/\log^2(2+\mathcal T_r)$，用 $W\le W_{5r}\le C M(h_*)$ 及 $M(h_*)^2\lesssim \rho(h_*)=Q(h_*)^{2/3}(h_* M(h_*))^{1/3}$，详见[两个场的估计](volume.md)。函数 $t/\log^2(2+t)$ 不减。一般有序相不能代入临界红外估计，且 $W$ 可以不消失。

(2) 允许重新选择减弱后各扇区的首态，未证明原首态在切割后仍保持同样的 Rayleigh 商。
