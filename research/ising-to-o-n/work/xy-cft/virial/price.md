# 径向偶极的局部密度和邻近费用

**研究推导，待复核。** 在[任意半径的同步归纳](general.md#任意外点的同步归纳)中，允许同一尺度任意多个偶极，且让每枚偶极的分离半径随位置改变。用相同的三维临界自由 XY 与[有效荷比](effective.md)的记号。下文只有模型常数，不按密度限制选择常数。

## 背景表和结论

给定若干标记 $u_i$，$R_i=s(u_i)$。每枚指定一个整数距离 $d_i$，满足
$$
      1\le d_i\le R_i,\qquad r(u_i,u_j)\ge\max(d_i,d_j)\quad(i\ne j).
$$
置
$$
     e_i=R_i/d_i,\qquad
     b_i=\lfloor\log_2\Lambda_{R_i}\rfloor,\qquad
     m_i=1+\#\{j:b_j=b_i\}.
$$
允许重复位置。后续取子表时**不改变这些参数**。取充分大的固定整数 $\kappa$，再定充分小的 $\epsilon>0$，令
$$
                       \epsilon_i=\frac{\epsilon}{m_i e_i^{4\kappa}} .
$$
只对满足 $\epsilon_i l_{d_i}\ge C_0$ 的标记配偶极，$C_0$ 取充分大。未配偶极的标记此处搁置。配偶极者称活动，取
$$
            s(v_i)=R_i,\quad |v_i-u_i|\le d_i/128,\qquad
            W_i=G_{v_i u_i}\gtrsim \epsilon_i^{-1} A_{l_{d_i}} .
$$
具体选择见下。对任意活动子表 $I$ 用[共同背景](tower.md)的 $K_I,F_I$。

外点只要求 $r(x,u_i),r(x,v_i)\ge d_i/32$ 对 $i\in I$ 成立。每个整数半径上都有外点。事实上若某点不符，则它距某个 $u_i$ 小于 $d_i/16$。沿保留最大绝对坐标的壳向一侧移动，取到离 $u_i$ 在 $[d_i/8,d_i/4]$ 之间的点。壳半径至少为 $R_i-d_i/16$，故有足够距离。由 $d_i,d_j\le r(u_i,u_j)$，所得点与其余各层也满足分离。这里 $d_i$ 充分大，整数取整不影响结论。

对任意两个外点 $x,y$，允许重合，记
$$
        \chi_i(x,y)=\min(1,\Lambda_{R_i}/\Lambda_l,\Lambda_h/\Lambda_{R_i}),
          \qquad l=\min(s(x),s(y)),\quad h=\max(s(x),s(y)).
$$
首先对 $J=I\setminus\{i\}$ 有
$$
     \frac{K_J(x,u_i)K_J(v_i,y)}{K_J(x,y)K_J(v_i,u_i)}
                         \lesssim \epsilon_i\,\chi_i(x,y).         \tag{1}
$$
其次存在正函数 $D,\widehat D$，使 $s(x)\le s(y)$ 时
$$
       \frac{K_I(x,y)}{G_{xy}}\asymp D(s(x))/D(s(y)),\qquad
       \frac{K_I(y,x)}{G_{xy}}\asymp\widehat D(s(x))/\widehat D(s(y)).
                                                                    \tag{2}
$$
令 $\eta=1/8$。每个比及其倒数均至多 $C(\Lambda_h/\Lambda_l)^\eta$。

对两对外点 $P=\{p,q\},N=\{a,b\}$，允许任何重合，令
$$
    L(x,y)=\max\left(1,\frac{\max(s(x),s(y))}{8r(x,y)}\right)^\kappa,
       \qquad U(P,N)=\prod_{x\in P,\ y\in N}L(x,y).
$$
保留[原来的两项配对和 $M_I$、间隙 $E$](span.md)，$\sigma$ 的重合项用 $1/\widetilde\Theta$，其余同该文。取固定 $\beta_0=2^\eta$，
$$
   B_I(E)=\beta_0^{\sum_{i\in I:R_i\in E}1/m_i}
                         \Lambda_{\inf E}/\Lambda_{\sup E},
             \qquad B_I(\varnothing)=1.
$$
每个 $b_i$ 档上 $\sum1/m_i\le1$，故有原来的
$B_I(E)\lesssim(\Lambda_{\inf E}/\Lambda_{\sup E})^{1-\eta}$。则
$$
 \boxed{\quad F_I(P;N)\lesssim M_I(P,N)
                 \sigma(P)\sigma(N) B_I(E) U(P,N). \quad}          \tag{3}
$$

## 选短偶极

按[任意半径的辅助端 (4)](effective.md#分离的两点与辅助端)，将该文的 $R$ 改用 $d_i$ 作距离下界，取 $c=1/32$。即取不超过 $c'\epsilon_i l_{d_i}$ 的最大二幂 $m$，在达到 $A_m$ 的二进距离沿坐标轴放置 $v_i$，保持原半径 $R_i$。由 $C_0$ 足够大，$m$ 存在。写 $d'_i=|v_i-u_i|$，则
$$
 \begin{gathered}
   \Theta_{d'_i}\gtrsim\epsilon_i^{\rho-1}
                 \widetilde\Theta_{d_i}
           \gtrsim\epsilon_i^{\rho-1} e_i^{-3(\rho-1)/2}
                 \widetilde\Theta_{R_i},\\
   G_{x v_i}\asymp G_{x u_i},\qquad
   C(x+v_i-2u_i)\lesssim
        (m_i e_i)^{C_\kappa}\epsilon^{1-\rho}
           G_{x u_i} W_i/\widetilde\Theta_{R_i}
                       \qquad(r(x,u_i)\ge d_i/32).
 \end{gathered}                                                      \tag{4}
$$
首行用[有效荷比 (1)](effective.md)及 $A_m$ 纪录，次行仍用相对梯度和无限臂三角。只在后续消去端标签时用到 (4) 的费用，归纳常数不依赖 $\epsilon^{-1}$。

比较[经过一层的真空二点比 (5)](effective.md)，其改动是
$$
              \frac{G_{xu_i}G_{v_i y}}{G_{xy} W_i}
                          \lesssim\epsilon_i\chi_i(x,y)^2 .        \tag{5}
$$
事实上先用 $d_i/32$ 为下界作双迹平均，支付 $C\epsilon_i$。若 $l>4R_i$，两端距都可取 $c l$，再付 $A_{l_l}/A_{l_{d_i}}\lesssim (d_i/l)^{1/2}$。若 $\Lambda_{R_i}/\Lambda_h$ 大，取 $h$ 之后的首个 $\mathcal E_*$ 半径，原证明完全不变。这里的 $l_l$ 即以较小半径 $l$ 为下标的有效半径。

## 同步归纳中的改动

先说明空表 (3)。令 $t$ 为最短异号距离，$r_0=\max(l_P,l_N)$，$l_P,l_N$ 是两对的最小半径。若 $t\asymp r_0$，如[任意半径版](general.md)直接用[相对四腿 (2)](effective.md)。总有 $t\le2r_0$。若 $t<r_0/8$，达到 $t$ 的异号对 $x,y$ 至少一个半径不小于 $r_0$，故 $L(x,y)\ge(r_0/(8t))^\kappa$。把相对四腿中的两个下标 $t$ 改到 $r_0$ 至多付 $C(r_0/t)^{3(\rho-1)+2\gamma}$，由[有效荷比 (1)](effective.md)。取 $\kappa=12$ 即足够。

保持[固定密度版的归纳次序](density.md#三个同时的估计)。已有 (1) 时，其子表变动式为
$$
      \left|\log\frac{K_I(x,y)}{K_H(x,y)}\right|
                   \le C\sum_{i\in I\setminus H}\epsilon_i\chi_i(x,y)
                 \quad(H\subseteq I).                               \tag{6}
$$
右侧全和至多 $C\epsilon(1+\log(\Lambda_h/\Lambda_l))$。所以[双侧试点恢复传递](density.md#从四腿恢复传递)对 (3) 一样适用，因为在两个相距足够多 $\Lambda$ 档的点对之间，所有异号腿的 $L(x,y)$ 都是一。实际二点的换端用[远方两个方向 (3)](effective.md#分离的两点与辅助端)。反过来对较短表用 (2) 及 (6)，由 (5) 得当前表的 (1)，见[原相对变化式 (2)](general.md#任意外点的同步归纳)。

## 如何选共同分母

在[间隙切分 (4)–(5)](span.md#换向后的两个新间隙)中，只须将指定的 $p,a$ 选成满足
$$
                        L(p,a)\le L(q,b).                          \tag{7}
$$
不另要求指定顺序时，交换 $(p,a)$ 与 $(q,b)$ 即可。事实上新两表为 $(P,\{a,u_i\}),(\{p,v_i\},N)$。两个新 $U$ 的乘积除以 $U(P,N)$，恰等于
$$
       \frac{L(p,a)}{L(q,b)}
          \prod_{x\in P}L(x,u_i)\prod_{y\in N}L(v_i,y)
                   \lesssim e_i^{4\kappa}.
$$
后一个上界用外点条件及半径相差超过四倍的点对无需付费。与 (1) 里的 $\epsilon_i$ 合并，得到原换向误差中 $C\epsilon$ 改成 $C\epsilon/m_i$，且另乘原表的 $U(P,N)$。原主项的外标签不变。

只在间隙非空且两端半径倍率大于四时，优先取间隙内部的一层。这时 (7) 自动成立，按原先就近的指定方法将间隙分成两段。主项的 $B$ 缩小倍率至少为 $\beta_0^{1/m_i}$。若预定的四腿上界常数为 $C_F$，本次只需
$$
        (1+C\epsilon/m_i)\beta_0^{-1/m_i} C_F
                       +C\epsilon C_F^2/m_i\ \le\ C_F .
$$
这可在固定 $C_F$ 后选 $\epsilon$ 充分小同时满足。

剩下的层按[单端一侧](span.md#只有一个端点的一侧)分三组，记 $t_1\le t_2\le t_3\le t_4$ 为四个原半径。

* 在 $R_i<t_2$ 且 $t_2>4t_1$ 的一组中，指定最小半径端及任一异号端，则 (7) 自动成立。保持同一分母去掉全组。分母与 $M_I$ 的相对比较用[固定密度版 (9) 后的子表比较](density.md#四腿的归纳步)，用 (6) 代替层数上界。新增长的间隙仍给 $C(\Lambda_{\max(t_1,R_i)}/\Lambda_{t_2})^{1-\eta}$，乘 $1/m_i$ 后按 $\Lambda$ 倍增区求和。$R_i<t_1$ 还可用 $\chi_i$ 收尾。
* 若 $t_2\le4t_1$，左组各层可任选满足 (7) 的两端。所有主项直接按 (6) 比较，合计倍率至多 $\exp(C\epsilon)$。误差中，若原间隙非空，含较小两端的一对用新层替换其中一个端后仍都不超过 $t_2$，故两个子间隙中有一段至少覆盖原间隙。因而 $B_J(E_1)B_J(E_2)\lesssim B_I(E)$。原间隙为空时亦然。误差的 $\chi_i/m_i$ 在左组可和。右组 $R_i>t_3$ 按 $t_4>4t_3$ 或反面完全相同。
* 中央组 $t_2\le R_i\le t_3$ 若有 $t_3\le4t_2$，亦任取 (7) 的两端，所有 $B$ 的相对比较有界，$\sum1/m_i\lesssim1$。若 $t_3>4t_2$ 且原间隙为空，仍直接用背景 Wick。否则两对径向分离，中央组仅余 $R_i=t_2,t_3$ 的层，按间隙两端指定，(7) 自动成立，$\sum1/m_i\le 2$。

于是最后三组的常数至多 $C+C\epsilon C_F^2$。如[固定密度版](density.md)先固定传递倍率，再固定相对变化、四腿的常数和双侧试点的倍率，最后取 $\epsilon$ 足够小，完成归纳。整个论证可同时倒转各偶极的方向。原来 $u_i,v_i$ 的位置角色若互换，外点条件对称，(5) 的两条腿只按 (4) 改变固定倍数。
