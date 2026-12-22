# 局部恢复若失败，最后入盒以后必须出现终点后验集中

**研究推导，待复核。** 在[固定片预测](patch.md)的严格指数非高斯复返列上给出另一项必要条件。只用真实初始图的一列未归一化桥。下文所有实验在足够大的有限自由盒中进行，估计在固定 $R$ 再取穷竭上极限有效。指定 $p$ 为连续场的盒质量指数，选
$$
                         1<\eta<\zeta<3-p .
$$
记 $a_R=X_R/R^3$。这里的后验是[最后入盒的扩充实验](last.md)中的条件分布，包含另外抽取的随机削弱。

## 需要控制的集中事件

固定 $0<\gamma<1,\ L>2$，取
$$
        D=Q_{\lfloor\gamma R\rfloor},\qquad
        E=Q_{\lfloor\gamma R/4\rfloor},\qquad
                  w\notin D,\quad |w|_\infty\le LR .
$$
法向可为任意带号坐标，以下写作 $e_1$。考虑 $b\in E$，当路径最后一次进入 $D$ 后全部位于 $b_1+\epsilon R$ 的下方（含这一高度），记事件 $S_\epsilon(b)$。设某列 $\epsilon_R\downarrow0$、相应外端 $w=w_R$ 上有
$$
        \limsup_R X_R^{-1}\sum_{b\in E}\mu_{w b}(S_{\epsilon_R}(b))
                       >a_0>0 .                                     \tag{1}
$$

给定足够小的固定二进数 $\alpha>0$。按[最后入盒](last.md#最后入盒的分解)产生起始图和从最后入步点开始的余桥。在 $E$ 中按边长 $s=dR$ 的二进格胞 $C$ 分割，只计完全放入 $E$ 的胞，$d$ 是足够小的固定二进比例。知道当前胞以后，用相对胞心的坐标。在
$[-s/2+4\alpha s,s/2-4\alpha s]$ 上均匀取 $t$，写
$$
 \begin{aligned}
      U_t&=\{z\in C:z_1\ge t\},\\
      A_t&=\{y\in C:t+\alpha s\le y_1\le t+2\alpha s,\
                             |y'|_\infty\le s/2-2\alpha s\}.
 \end{aligned}
$$
停在余桥首次进入 $U_t$ 的步，位置记为 $z$，不读此次时间。$b\in A_t$ 时必有这步。记 $q$ 为当时半径，$h_y=F^q_{zy}$，$H_t=\sum_{y\in A_t}h_y$。给定此前资料和终点在 $A_t$ 中的限制，终点实际分布为 $h_y/H_t$。在 $H_t=0$ 时忽略。取
$$
   \mathcal H_R(d,\alpha)=\frac1{\alpha X_R}
      \sum_C\mathbb E_t\sum_{b\in A_t}
          \int\mathbf1_{\{|A_t|h_b>\alpha^{-\eta}H_t\}}
                                  \,d\widetilde\mu_{w b} .           \tag{2}
$$
无需在此式中保留 (1) 的单侧限制。

则对所有充分小的固定 $\alpha$ 都有
$$
        \boxed{\qquad
               \limsup_{d\downarrow0}\limsup_R
                       \mathcal H_R(d,\alpha)\ge c a_0 ,
           \qquad}                                                   \tag{3}
$$
$c>0$ 可取与 $\alpha$ 无关。在 (2) 中把指标换成一，总质量一致有界。实际 $b$ 距 $z$ 至少 $c'\alpha s$，因为 $U_t$ 从外部进入，两种边界都留了余量。终点偏置要求的倍数 $\alpha^{-\eta}$ 可任意大。以下证明还允许把 $d$ 限在一列放大后返回原表的比例上。

## 可用的短探针

固定 $\alpha$ 后，有任意小的 $d$ 满足
$$
       g_s\asymp a_s:=X_s/s^3,\qquad
                g_*:=g_{\lceil 6\alpha s\rceil}
                       \ \gtrsim\ \alpha^{-\zeta} a_s .          \tag{4}
$$
常数与 $d,\alpha$ 无关，$R$ 的门槛可依赖它们。确实按[双向复返](../selection/return.md#结论)选向内比例使切换单位后的场律及矩回到原场。定点位移的归一二点值也收敛，先用[分离解析图](plane.md#只在分离构形上取极限)在 $R$ 极限下读取，再在复返的极限场上用径向单调性及小盒逼近读取。最终 $g_*/a_s$ 趋于原场的 $C(6\alpha e_1)$，其在 $\alpha\downarrow0$ 是 $\alpha^{p-3+o(1)}$；$g_s/a_s$ 趋于 $C(e_1)>0$。这里 (1) 与 (4) 沿同一格距列使用。

同一取法还可要求
$
       \sum_{\substack{|u_1|\le 6\alpha s\\ |u'|_\infty\le2s}}G(u)
                                   \lesssim \alpha s^3 a_s .
$
事实上对固定 $\alpha$ 用相同次序取两次极限。左侧除以 $s^3a_s$ 趋于 $C$ 在相应薄带中的积分，因两次位移测度弱极限在边界均无质量。该积分至多为 $12\alpha$ 乘 $C_\Pi$ 在半径二的平面盒内的积分，有限性在此用到 $p>1$。这一步既没有把薄带宽度先取到一层，也没有要求[原格点的单层余量](contact.md)有界。

对 $y\in A_t$ 指定一组侧后方点
$$
          B(y)=\{x\in C:t-2\alpha s\le x_1\le t-\alpha s,\
                                 |x'-y'|_\infty\le\alpha s\}.
$$
若其中少于一半的点满足 $F^q_{y x}\ge g_*/4$，就称 $y$ 为坏点，集合记作 $B_*$。 对每个固定 $b\in A_t$ 有
$$
             \int\frac{|B_*|}{|A_t|}\,d\widetilde\mu_{w b}
                                 \lesssim \alpha^\zeta a_R .         \tag{5}
$$
事实上在原图上 $G_{xy}\ge g_*/2$，可先取大自由盒，因所有这些位移一范数不超过 $6\alpha s$。在[最后入盒损失 (1)](last.md#探针损失的精确式)中平均 $y\in A_t,\ x\in B(y)$，右侧至多
$$
                  C a_R\left(a_s+a_R\right).
$$
其中 $G_{w y},G_{w x},G_{w b}$ 都至多 $C a_R$，两处 $b$ 腿位移都留在上述薄带，行和只需 $C\alpha s^3a_s$，且 $x$ 的每个位置在联合平均下权至多 $C/(\alpha s^3)$。探针出 $D$ 的代价也是 $C a_R$。用 $a_R\lesssim a_s$ 及 (4) 除以 $g_*/8$ 就得 (5)。

因此对所有 $C,t$ 及 $b\in A_t$，在 (2) 的求和与单位下，实际终点为坏点的质量至多为
$$
                         \mathcal H_R(d,\alpha)+C\alpha^{\zeta-\eta}
                                                                    \tag{6}
$$
的上极限。确实条件于无指定终点的停止记录和 $b\in A_t$ 后，未达到 (2) 门槛的坏点所占比例至多为 $\alpha^{-\eta}|B_*|/|A_t|$。按 (5) 对真实 $b$ 求和，$\sum_C|A_t|\lesssim\alpha R^3$。这是使用后验门槛的一步，不直接用均匀计数替代它。更精确地，(6) 中的 $\mathcal H_R$ 可在 (2) 的被积式内加乘 $\mathbf1_{\{b\in B_*\}}$，下文得出的 (3) 也保留这个加强。因而后验集中必须和同一真实终点的大量短探针损失同时发生。

## 从好终点产生一次失效

对于任意 $x\in C$，令 $Y_x$ 为满足 $x\in B(y)$ 及 $F^q_{y x}\ge g_*/4$ 的 $y\in A_t$。按[后方换端 (4)](flat.md#进入前方半盒以后向后换端)的二访 Cauchy 得
$$
                   h_x\gtrsim (g_*/X_s)\sum_{y\in Y_x} h_y .        \tag{7}
$$
这次 $y$ 也可被削弱。对 $z\to x$ 双份迹，把端点半径 $q_z q_x$ 乘到测度上，以 $q_y^2/F^q_{y x}$ 加权 $y$ 的访问。一次矩正是 $\sum_{Y_x}h_y$，二访的两项求和至多为 $4\sum_{y,v\in Y_x} h_y F^q_{yv}/F^q_{yx}$，包括对角。用 $F^q\le G$ 即得 (7)。

以 $r\ll\alpha s/K$ 细分成子胞 $D'(x)$。在 $z$ 以前含此次入步若余桥已到过该子胞的 $K r$ 放大盒，则删去该 $x$。如[小盒误差](flat.md#先前碰到过的小胞)，在 (2) 的单位下，删去的 $x$ 数超过 $c_1\alpha^3s^3$ 的质量至多为
$$
                       C_{\alpha,K}(r/s)(R/s)^3 .                   \tag{8}
$$
固定 $b\in A_t$ 时，所有相关 $x$ 到 $b$ 均至少 $2\alpha s$。在全链上放大事件，使用[全图小盒命中](../transport/box.md)，常数允许依赖 $\alpha$。取 $c_1$ 充分小，除去该项以后每个好 $y$ 在 (7) 里至少出现 $c_1\alpha^3s^3$ 次。故能换出的 $x$ 总质量至少为好终点质量的 $c_\alpha>0$ 倍。

每个换出的终点必满足，余桥在首次进入 $D'(x)$ 的放大盒以前有 $v\in C$ 且 $v_1>(c_{D'(x)})_1+\alpha s/2$；取 $v=z$ 即可。记为 $J_{D'(x)}$。这是在余桥上的判定，只用子胞和相应的停止前缀。在 (7) 前后保持任何上级胞的旧筛选，只须在本次 $U_t$ 入步以前已经确定。上级的 $J$ 判定都满足此条件，因为 $U_t\subset C$。换端时在给定前缀的余图上计算，用[最后入盒分解](last.md#最后入盒的分解)保证仍是相同的最后入步。每份旧记录都可以在 (6)、(8) 的误差中放掉。

## 按比例选择一串试验

从 (4) 的比例中取递减的 $d_i$，$s_i=d_iR$，$r=s_{i+1}$，使 (8) 小于 $2^{-i}$，并从一个足够小的 $d_1$ 开始。初始完全放入 $E$ 的胞以外至多损失 $C d_1 X_R$，因为每个 $G_{wb}\lesssim a_R$。后代按原来的嵌套分割，不必加上别的胞。令 $P_i$ 是以前各次 $J$ 未发生的质量除以 $X_R$。$P_1\lesssim1$。在实现 (1) 的子列上，对每个固定有限的层数，所有 $P_i\ge a_0/2$ 于充分大 $R$，因为 $S_{\epsilon_R}(b)$ 保证不发生这些 $J$。

每一层对内点 $b$ 有 $\Pr_t\{b\in A_t\}\ge c_2\alpha$，只除去距胞边界 $7\alpha s$ 以内的点。这样的边界点总质量除以 $X_R$ 至多 $C\alpha$，只用未限制的真终点质量 $\mu_{w b}(1)\lesssim a_R$。把 (6)、(8) 从 $A_t$ 的保留质量扣除，用 (7) 后对 $t$ 平均，得到
$$
 P_i-P_{i+1}\ge
 c_\alpha\alpha
  \big[c_2(P_i-C\alpha)-
         \mathcal H_R(d_i,\alpha)-C\alpha^{\zeta-\eta}-2^{-i}\big]
                                                                    \tag{9}
$$
允许热力学极限和固定比例格距极限里的趋零误差。对固定 $\alpha$ 先取 $R$ 极限，再增加层数；若 $\alpha$ 足够小而 (3) 不成立，则右侧在一串任意多的层上有固定正下界，矛盾。

## 对局部恢复的意义

若[任意固定片的预测 (1)](patch.md#固定片内的预测误差若不消失就有反复的宏观折返)失败，则存在 $\gamma,L$、一列 $w_R$ 和 $\epsilon_R\downarrow0$ 使 (1) 成立，允许反转法向。确实按该文最后的两窗比较，先固定充分小的 $h$，必有一列 $d\downarrow0$ 和大半径，使
$$
 X_R^{-1}\sum_{cR\le |v|_\infty\le L'R}
         \mu_{v0}\{\text{在最后进入 }Q_{\lfloor aR\rfloor}
            \text{ 后不越过指定方向的 }3dR\text{ 高度}\}
$$
有正下界。因原桥避开片，走到真正终点以前的这一整段始终在同一侧。取 $\gamma$ 充分小，对每个 $b\in E$ 将路径平移至终点 $b$，外端变为 $w=b+v$，在 $D$ 外。$D$ 包含于平移后的 $b+Q_{\lfloor aR\rfloor}$，故它的最后入步只会更晚，单侧条件保持。对 $b$ 求和再对可能的 $O(R^3)$ 个 $w$ 取最大值，便得到 (1)。固定有限半径先取大自由盒，可令 (4)–(9) 涉及的有限个格点与路径边缘逼近同时满足。

本页没有排除 (3)。关键缺口是远处真终点在随机余图上相对同一小带内均匀分布的集中，特别是它与早先大幅往返留下的短程损失能否同时发生。
