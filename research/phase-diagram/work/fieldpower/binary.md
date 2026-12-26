# 弱半径记录下的软圆周和真实路径损失

研究推导，待复核。三维齐次偶周期盒，体积 $V$，$N\ge3$，逆温度在正紧区间。场 $hX$，$0<h\le1$，$z_i=X_i+\mathrm iY_i$，$a_i=|z_i|^2$，$S=\sum_i X_i$。原图均值记为 $M=\langle X_i\rangle$，$c_j=\langle z_i^j\rangle$。下面给出一种在删路后仍封闭的观测。可以同时控制原始图的局部径向响应平方和，以及削弱图上实际产生的场导数。两种响应不能直接互换。

## 条件分布

先在正交补对边指数作实幂展开，给定这些颜色的各边重数 $L$，在 $i$ 的总度数为 $2\ell_i$。如[固定可见次数](../center/occupation.md#展开与条件图)，积分正交补方向只取各色偶度。活动平面在各点有独立均匀角，平方半径的先验为 $\operatorname{Beta}(1,k_i)$，其中 $k_i=(N-2)/2+\ell_i$。图上保留指数
$$
         \sum_{i\sim j} J_{ij}\Re(z_i\bar z_j)+h S .
$$
给定半径后，各点另独立产生一位记录 $U_i=\pm1$，概率为 $(1\pm\delta a_i)/2$。$\delta>0$ 是充分小的固定数。取 $p$ 在 $[1/4,3/4]$ 上均匀，每点以概率 $p$ 独立揭示其记录。把 $p,L$、揭示集合及所见的位合记为 $R$。在给定 $R$ 的条件模型中，各点的未归一化先验相对 $da$ 有密度
$$
             w_i(a)=(1-a)^{k_i-1}(1+\lambda_i a),
             \qquad |\lambda_i|\le\delta .                          \tag{1}
$$
未读位置取 $\lambda_i=0$，已读位置取 $\lambda_i=\delta U_i$。下文允许任意表 (1)，$k_i\in\{1/2\}\cup[1,\infty)$，允许将 $w_i$ 乘任意正常数。在表 $w$ 下写
$$
  m_i=\langle z_i\rangle_w,\quad A_i=\langle z_i^2\rangle_w,\quad
  D_i=\langle z_i^3\rangle_w,\quad E_i=\langle z_i^4\rangle_w .
$$
所有 $h$ 导数都固定表 $w$。令
$$
    (Tw)(a)=\tfrac12\int_a^1 w(v)\,dv,\qquad
    \kappa_i=-h\partial_h\log\frac{Z(w^{+i})}{Z(w)},
$$
其中 $w^{+i}$ 只在 $i$ 换成 $Tw_i$，配分包含未归一化密度。则
$$
  \boxed{\quad
  0\le \kappa_i\asymp h\operatorname{Cov}_w(a_i,S)
          \le 2 A_i,\qquad
  \frac1V\sum_i\mathbb E_R\kappa_i^2\le C h M .
          \quad}                                                    \tag{2}
$$
在第一串中 $2$ 只用于协方差的上界。第二式只说原始随机表，常数不读体积和次数。

## 单点比较

直接积分给
$$
   \frac{Tw_i(a)}{w_i(a)}=
      \frac{1-a}{2k_i}
         \left(1+\frac{\lambda_i(1-a)}{(k_i+1)(1+\lambda_i a)}\right).
$$
因此 $Tw_i$ 仍是 (1)，新参数为 $k_i+1,\lambda_i k_i/(k_i+1+\lambda_i)$。比值的负导数在 $[c/k_i,C/k_i]$ 内。给定其它半径后改变一点的方向配分只变有界倍，故 $\langle 1-a_i\rangle_w\ge c$。全部平方半径有 FKG 格条件，这是[圆周配分的比较](../disorder/charge.md#两个平面比较)中只用一个圆周的情形。给定半径时 $S$ 的角平均随各半径不减，故给定 $a_i$ 时 $S$ 的条件均值随它不减。用单坐标协方差的独立副本式，即得 (2) 中的双向比较。对任意 $j\ge1$，$\langle z_i^j\rangle_w$ 随各位置施加 $T$ 不增，理由相同。又由[角荷比较](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)、FKG 和 Jensen，
$$
        A_i\ge m_i^4,\qquad D_i\ge m_i A_i^2\ge m_i^5 A_i .          \tag{3}
$$

要证协方差上界，先有 $h\partial_h A_i\le 2A_i$。确实单点正负两荷源 $s,t$ 的配分忽略正常数为
$$
       (1+\lambda)F_k(st)-\lambda k F_k'(st),\qquad
       F_k(v)=\sum_{n\ge0}\frac{v^n}{n!(k+1)_n}.
$$
这里 $(k+1)_n$ 是上升阶乘。用[单点谱表示](../../../ising-to-o-n/work/lee/response.md#单点谱表示)的 Bessel 乘积，$F_k$ 是 $\prod_j(1+4v/j_{k,j}^2)$，半整数阶同样适用。把 $F_k$ 换成有限截积 $P$，该线性组合仍只有实根，由 $P'/P$ 在上半平面虚部为负即可。各系数非负且常数项正，因为逐系数 $P'\le P/(k+1)$，由有限个倒根之和至多 $1/(k+1)$。因此全部根严格负。由此得到有界于固定倍 $F_k$ 的逐系数逼近。按所引单点谱表示对边施加正负两荷的配对算子，紧集收敛由有界自旋的指数展开支配。再按[同号齐次化](../anisotropy/harmonic.md#改变场强的两个界)得同号荷对数偏导的符号，用共同旋转或总荷平衡即给所需微分界。

还需 $\partial_h\langle Y_i^2\rangle_w\le0$。给定两坐标平方 $x=X^2,y=Y^2$，两个符号图独立。在 $x$ 增、$y$ 减的序下，长度表正关联。对 $k\ge1$ 的单点，$\log w(x+y)$ 凹，直接有格条件。$k=1/2$ 时沿[两块长度的比较](../center/occupation.md#两块长度的比较)用单点更新。只需证给定其它点和本点 $x$ 后，$y$ 随 $v=1-x$ 随机不减。写 $y=vt$，则 $t$ 相对 $\operatorname{Beta}(1/2,1/2)$ 的密度正比于
$$
            (1+\lambda-\lambda v(1-t))G(vt),
$$
$G$ 是第二套符号配分，有非负幂级数，且在 $[0,1]$ 的最大与最小之比一致有界。记 $t$ 的概率密度为 $f_v$、分布函数为 $F_v$。固定 $0<d<v$，对 $\log v$ 求 $\Pr(y\le d)$ 的导数，令 $s=d/v$。上端贡献 $-s f_v(s)$，$G$ 的贡献非正，因为 $rG'(r)/G(r)$ 不减；前一因子的对数导数有界于 $C\delta$，故其贡献至多为 $C\delta F_v(s)$。由与反正弦律的双向有界比较，$s f_v(s)\ge c F_v(s)$。取 $\delta$ 充分小即得断言。其它点变动时单点核的保序性仍由两个符号配分的格条件给出，遂有上述正关联。$S$ 的条件均值在该序下递增，故得横向导数符号。使用 $a_i=\Re(z_i^2)+2Y_i^2$ 即证 (2) 的逐点上界。

## 未削弱表的平方和

等价地，给每点独立的 $[0,1]$ 均匀时钟，依次揭示。给定 $L$ 和全部时钟，$hS$ 的条件均值是鞅。每次读到 $U_i$ 时，条件均值增量的条件二阶矩为
$$
    \frac{\delta^2 h^2\operatorname{Cov}(a_i,S\mid\text{过去})^2}
         {1-\delta^2\mathbb E(a_i\mid\text{过去})^2}.
$$
全部平均后，总和至多为 $h^2\operatorname{Var} S\le VhM$，末步用原图 $M/h$ 不增。给定第 $i$ 个时钟为 $p$，其余各点正是独立以概率 $p$ 先读。若还预读了 $U_i$，局部协方差仍与预读前相差有界倍，因为 $a_i$ 的密度只乘上下有正界的因子，而 $S$ 给定 $a_i$ 的均值没有变化，且随 $a_i$ 不减。限制时钟在 $[1/4,3/4]$，即得 (2) 的平均式。

## 真实的软前缀损失

对一条从 $x$ 走到 $i$ 的有限游走 $\gamma$，将每次出发点的先验施加一次 $T$，记所得表为 $w^\gamma$。允许零步。上标 $\gamma$ 表示在此表取值。写
$$
     P_i^R(F)=\sum_{\gamma:x\to i}
           h\prod_{e\in\gamma}J_e\,
                    \frac{Z(w^\gamma)}{Z(w)}F(\gamma) ,
$$
起点在全图求和。置 $B_R=\langle S\rangle_w$。则
$$
 \boxed{\begin{aligned}
    h(B_R-h B_R')&=\sum_i P_i^R(m_i^\gamma\kappa_i^\gamma),\\
    P_i^R(\langle z_i^j\rangle_{w^\gamma})
       &\asymp_j (1+k_i)\langle z_i^{j+1}\rangle_w
                                        \qquad (j\ge0).
 \end{aligned}}                                                       \tag{4}
$$
第一式为等式，求导只在条件模型中作。

证明如下。$2n$ 个端头的每种实配对有单点权
$$
     t_n(w)=\frac1{2^n n!}\int_0^1 a^n w(a)\,da,\qquad
          t_n(Tw)=t_{n+1}(w).
$$
从 $i$ 的一枚外腿走一步，得到
$$
        m_i=\frac{Z(w^{+i})}{Z(w)}
                   \left(h+\sum_j J_{ij}m_j^{+i}\right).
$$
右端每一次出发，包括终止在场腿，均须付一次 $T$。对整条路展开，除去最终一个 $h$，场强只在首尾配分比中。对这个比的对数取 $-h\partial_h$，逐次相加的正是 $\kappa$。先按所选访问前的路径求和，余段付 $m_i^\gamma$，即得首式。有限图上积分密度反复施加 $T$ 后的总质量至多为原质量除以 $2^v v!$，其中 $v$ 是施加次数，故可以逐项求导。

在 $i$ 多接一枚 $z_i$ 外腿，沿反向游走接到场腿。其余 $j$ 枚同号腿不能与它相接。按[反向前缀](prefix.md#加回一枚同号荷)的编号计算，除 $i$ 外各点的配对分母恰由 $T$ 付清。若新图在 $i$ 共 $n+1$ 个配对，原权除以新权是 $t_n(w_i)/t_{n+1}(w_i)\asymp 1+n+k_i$。反向从指定新腿出发必到场端，故正好读回所有项。给定全部半径后的角图上，带固定 $j+1$ 同号腿的普通度数有统一指数矩，见[有限荷度数界](../disorder/charge.md#有限荷下的局部度数)，与 $k_i$ 无关。就得到 (4) 第二式。

用 $\mathbb E_0$ 表示一起平均 $R$ 及独立均匀的 $i$。对固定 $t>0$ 和 $j\ge0$，
$$
      \mathbb E_0\big[e^{t k_i}\langle z_i^j\rangle_w\big]
                   \le C_{t,j}c_j\le C_{t,j}M^j.                    \tag{5}
$$
确实，先平均揭示记录，再在正交补重数图中把 $i$ 的入射边按常数倍放大。给定活动半径，正交补配分只变有界倍，活动角图带荷的读数非负，故首个上界成立。末步用原图的同号比较。

## 原幂同阶时的必要分离

取[同阶序列](shell.md#从热力学弱场取样)，即 $u=M^{1/5}\to0$，$h\asymp u^{11}$，$h(M-hM')\gtrsim u^{16}$。按
$$
       \mathbb E_* F=
       \frac{\mathbb E_0 P_i^R(m_i^\gamma\kappa_i^\gamma F)}
            {\mathbb E_0 P_i^R(m_i^\gamma\kappa_i^\gamma)}
$$
定义记录、位置及前缀的联合概率。分母与 $u^{16}$ 同阶。对任给 $\epsilon>0$，除去至多 $\epsilon$ 的概率，以下同时成立，常数允许依赖 $\epsilon$：
$$
 \boxed{\begin{gathered}
      k_i\lesssim 1,\qquad
      m_i^\gamma\asymp u,\quad
      \kappa_i^\gamma\asymp A_i^\gamma\asymp u^4,\quad
      D_i^\gamma\asymp u^9 ,\\
      m_i\ge m_i^\gamma,\quad A_i\ge A_i^\gamma,\quad
      D_i\ge D_i^\gamma,\qquad
      \kappa_i^2\lesssim u D_i .
 \end{gathered}}                                                    \tag{6}
$$
例如在 $D_i\le u^{7+\eta}$ 的部分，$\kappa_i/\kappa_i^\gamma=O_\epsilon(u^{\eta/2})$，对任意固定 $\eta>0$ 都成立。反之，在 $\kappa_i\gtrsim u^4$ 的部分，必须 $D_i\gtrsim u^7$，比削弱后三次谐波大至少 $u^{-2}$ 的常数倍。因而不能在两种读数都保持常数倍的区域取到原幂。

由全方差公式和 (4)，分母等于
$$
           h(M-hM')+h^2 V^{-1}\operatorname{Var}_R B_R ,
$$
故有下界。由 (2)、(3) 有 $m_i^\gamma\kappa_i^\gamma\le C(A_i^\gamma)^{4/5}(D_i^\gamma)^{1/5}$，再用 (4)、(5) 得上界。相同计算在 $k_i$ 过大时给指数小的相对质量。按 (3) 分别在 $m_i^\gamma\le c u$、$m_i^\gamma\ge K u$ 处用 $C c u A_i^\gamma$、$C(Ku)^{-4}D_i^\gamma$。在 $A_i^\gamma>K u^4$ 处用 $C D_i^\gamma/(K u^4)$。留下 $m_i^\gamma\asymp u$ 后有 $A_i^\gamma\gtrsim u^4$、$D_i^\gamma\gtrsim u^9$，故 $\kappa_i^\gamma<c' u^4$ 的部分相对质量至多为 $O(c')$，而 $D_i^\gamma>K' u^9$ 的部分相对质量至多为 $O(1/K')$，这里已限制 $A_i^\gamma\lesssim u^4$。这证明第一行。

第二行的前三个比较来自先验递减改权。保留第一行后，对任意只看 $R,i$ 的非负测试 $F$，其带标记期望至多为
$$
           C_\epsilon u^{-15}\mathbb E_0[D_i F] ,
$$
因为 $m_i^\gamma\kappa_i^\gamma\le C u A_i^\gamma$，可用 (4) 接回。取 $F=\kappa_i^2/D_i$ 再用 (2)，所得上界为 $C_\epsilon u$。用 Markov 即得 (6)。

仍需控制删去前缀时响应的大幅增加，或未削弱模型中三次谐波对稀有记录的集中。单靠 (2) 的无权平方界还没有排除两种情形。
