# 穿过任意径向偶极表的四腿估计

**研究推导，待复核。** 取[径向传递因子](factor.md)的临界自由 XY、偶极层表 $I$ 及 $G,A,\Lambda,\Theta,K_I,F_I$。下界 $M_*$ 可再增大。写 $P=\{p,q\},N=\{a,b\}$，四枚外标签均取合格半径，并相对全部偶极满足[分离 (1)](crossing.md)。对异号外标签也要求
$$
      r(x,y)\ge c_0\max(s(x),s(y))
                        \qquad (x\in P,\ y\in N).
$$
不妨设 $c_0\le1/8$。**同号外标签允许重合**。记
$$
 \begin{gathered}
    M_I(P,N)=K_I(p,a)K_I(q,b)+K_I(p,b)K_I(q,a),\\
    l_P=\min(s(p),s(q)),\qquad h_P=\max(s(p),s(q)),\\
    \sigma(P)=
        \begin{cases}
          \min(1,\Lambda_{r(p,q)}/\Lambda_{h_P}),&p\ne q,\\
          1/\Theta_{h_P},&p=q,
        \end{cases}
 \end{gathered}
$$
另一对同理。若 $h_P<l_N$，令 $E=(h_P,l_N)$ 为两对的径向间隙。若 $h_N<l_P$，则取 $E=(h_N,l_P)$。其余情形置 $E=\varnothing$。记
$$
       m_I(E)=\#\{i\in I:R_i\in E\},\qquad
       B_I(E)=2^{m_I(E)}\Lambda_{\inf E}/\Lambda_{\sup E},
                \quad B_I(\varnothing)=1 .
$$

当 $\epsilon\le\epsilon_0(c_0)$，有
$$
   \boxed{\quad F_I(p,q;a,b)\le
        C\,M_I(P,N)\,\sigma(P)\sigma(N) B_I(E).\quad}              \tag{1}
$$
$C$ 仅依赖模型与 $c_0$。由于相邻偶极层的 $\Lambda$ 比至少为 $M_*$，对任一间隙都有
$$
       B_I(E)\le 2(\Lambda_{\inf E}/\Lambda_{\sup E})^{1-\eta},
                          \qquad \eta=\log_{M_*}2 .                 \tag{2}
$$
因此可保留任意固定的小于一的正幂次，层数任意，重合端的 $\Theta$ 不必取幂次损失。

空表时，由[原格四腿 (2)](signal.md)及合格半径的 $G\asymp A$ 即得。具体地，若 $h_P<l_N$，则最短异号距离可比于 $l_N$。对 $P$ 的同号因子支付 $\sigma(P)\Lambda_{h_P}/\Lambda_{l_N}$，重合时用 $\Theta_{l_N}/\Theta_{h_P}\gtrsim(\Lambda_{l_N}/\Lambda_{h_P})^4$。对 $N$，若 $l_N<h_N/2$ 则 $\sigma(N)\asymp1$，否则最短异号距离可比于 $h_N$。两区间交叠时，对 $l_P\ge h_P/2$ 的一对，最短异号距离至少为 $c h_P$，故仍可取 $\sigma(P)$。$l_P<h_P/2$ 时该因子可比于一。另一对相同。

## 经过一层的两点比

取任意 $i\in I$，记 $J=I\setminus\{i\}$。对异号端 $x,y$，设 $l=\min(s(x),s(y)),h=\max(s(x),s(y))$，则
$$
 \frac{K_J(x,u_i)K_J(v_i,y)}{K_J(x,y)K_J(v_i,u_i)}
        \le C\epsilon \min\left(1,(R_i/l)^{1/2},(h/R_i)^{1/2}\right).
                                                                    \tag{3}
$$
事实上，分母最末项可比于 $W_i$，见[端层比较 (5)](tower.md)。先设 $s(x)\le s(y)$。由[传递因子 (1)–(2)](factor.md)，$s(u_i),s(v_i)$ 在 $D,\widehat D$ 的比中均可换为 $R_i$，损失有界。若 $l\le R_i\le h$，上式左边至多常数乘 $A_i/W_i$。若 $R_i<l$，在 $A_i/W_i$ 之外还乘
$$
      \frac{A_l}{A_i}
          \frac{D(R_i)\widehat D(R_i)}{D(l)\widehat D(l)}
                   \lesssim (R_i/l)^{1/2} .
$$
这里用 $A_l/A_i\lesssim R_i/l$，且半径倍率每 $1024$ 才有至多一个层距。若 $R_i>h$，则改乘
$$
      \frac{A_i}{A_h}
          \frac{D(h)\widehat D(h)}{D(R_i)\widehat D(R_i)}
                   \lesssim (h/R_i)^{1/2} .
$$
反向同理。由[相对变化 (7)](tower.md)，$K_I(x,y)/K_J(x,y)=1+O(\epsilon)$。$M_I/M_J$ 也满足这一结论。

## 换向后的两个新间隙

指定一正一负端 $p,a$。置 $P'=\{p,v_i\},N'=\{a,u_i\}$。由[共同分母换向 (8)](tower.md)有
$$
 \begin{aligned}
  \frac{F_I(P;N)}{K_I(p,a)}
       &\le \frac{F_J(P;N)}{K_J(p,a)}
               +\frac{\mathcal R_i}{K_I(p,a)},\\
   \mathcal R_i
       &=\frac{F_J(P;N') F_J(P';N)}
                         {K_J(p,a)K_J(v_i,u_i)} .
 \end{aligned}                                                      \tag{4}
$$
$F_I(P;N)$ 只略写两个有标签的点对。每个新四点仍满足全部半径及分离条件。记 $E_1,E_2$ 是 $(P,N'),(P',N)$ 的间隙。设对较短的表 (1) 已以常数 $C_*$ 成立。由 (3)，
$$
      \mathcal R_i \le C C_*^2\epsilon\,\chi_i
                   M_I(P,N)\sigma(P)\sigma(N) B_J(E_1)B_J(E_2),
                                                                    \tag{5}
$$
其中 $t_1\le t_2\le t_3\le t_4$ 是四个原标签的半径顺序，且
$$
                  \chi_i=\min(1,(R_i/t_1)^{1/2},(t_4/R_i)^{1/2}).
$$
确实，在 $M_J(P,N')M_J(P',N)$ 的每个乘积中必有 $K_J(x,u_i)K_J(v_i,y)$。用 (3) 并消去分母，余下即为 $M_J(P,N)$ 的一项。新出现的 $\sigma(P'),\sigma(N')$ 均有界。原先两份 $\sigma$ 各保留一次。

若 $m_I(E)>0$，即取 $R_i\in E$，指定各对中最靠近该间隙的端。设 $h_P<l_N$。则两个新间隙为
$$
                 (h_P,\min(l_N,s(u_i))),\qquad
                 (s(v_i),l_N)
$$
（倒置的区间作空集）。它们都在 $E$ 中，中间的重叠或未覆盖部分只可能在 $[R_i,2R_i]$，没有 $J$ 中的层。因此
$$
              B_J(E_1)B_J(E_2)\lesssim B_I(E)/2 .
$$
另一方向同理。主项的 $B_J(E)=B_I(E)/2$。故将 (4) 乘回 $K_I(p,a)$，用 (3)、(5) 后，(1) 所需常数至多
$$
                   (1+C\epsilon)C_*/2+C\epsilon C_*^2.             \tag{6}
$$

## 只有一个端点的一侧

余下处理 $m_I(E)=0$。若 $E=\varnothing$ 且 $t_3>4t_2$，必有每对各一个半径不超过 $t_2$、另一个至少 $t_3$，故两个 $\sigma$ 都可比于一，直接用[背景 Wick (6)](tower.md)。其余情形把 $I$ 分为
$$
             R_i<t_2,\qquad R_i>t_3,\qquad t_2\le R_i\le t_3 .
$$
第三部分至多两层。若 $t_3\le4t_2$，这是半径间隔的结论。若 $t_3>4t_2$，则 $E=(t_2,t_3)$ 中没有层。

先在 (4) 中逐一去掉第一部分，始终指定半径为 $t_1$ 的端，另一端任选异号。换号时背景也整体反向，故不妨最小半径端为 $p$。有两件事。

* 在删去这组任意多层后，$M_I(P,N)/K_I(p,a)$ 在固定倍数内不变。因为此比为
  $$
               K_I(q,b)+K_I(q,a)\frac{K_I(p,b)}{K_I(p,a)}.
  $$
  $q,a,b$ 的半径都至少为 $t_2$，前两个两点由[去掉两端外的偶极 (2)](crossing.md)在固定倍数内不变。末项的比由[传递因子](factor.md)可比于
  $(G_{pb}/G_{pa})D(s(a))/D(s(b))$。这些 $D$ 的定义只取半径至少 $64t_2$ 的层。
* 对仍在表中的 $i$ 属第一部分，令 $l=\max(t_1,R_i)$。则
  $$
         B_J(E_1)B_J(E_2)\lesssim B_I(E)
                         (\Lambda_l/\Lambda_{t_2})^{1-\eta}.        \tag{7}
  $$
  用 (2) 先界住第一项。第二项中 $P'$ 的最大半径在 $[l,2l]$，$N$ 的最小半径至少 $t_2$。若原间隙为空，直接用 (2)。若原间隙非空，则 $N$ 的最小半径为 $t_3$，原区间 $(t_2,t_3)$ 中并无层。因此新间隙至多有 $2+\log_{M_*}(\Lambda_{t_2}/\Lambda_l)$ 层。按定义得 (7)，其中 $\Lambda_{2l}\lesssim\Lambda_l$。

在 $R_i<t_1$ 部分用 $\chi_i$ 的半径衰减，在 $t_1\le R_i<t_2$ 部分用 (7) 的 $\Lambda$ 衰减，各有可和的几何级数。故 (4) 的主项直接保留至去掉整组之后，所有误差合计在乘回原分母后至多
$$
            C C_*^2\epsilon\, M_I(P,N)\sigma(P)\sigma(N) B_I(E).
$$

再指定半径 $t_4$ 的一端去掉第二部分。设该端为 $p$，则 $K_I(p,b)/K_I(p,a)$ 可比于
$(G_{pb}/G_{pa})\widehat D(s(b))/\widehat D(s(a))$。由[一次切口 (5)](factor.md)及其后对比值的解释，只用到 $s(a),s(b)$ 之间的中间表，故仍在固定倍数内不变。此时 (7) 右侧的末因子为
$(\Lambda_{t_3}/\Lambda_{\min(t_4,R_i)})^{1-\eta}$。因为 $P'$ 的最小半径在 $[\min(t_4,R_i),2\min(t_4,R_i)]$ 中，$N$ 的最大半径至多为 $t_3$，若原间隙非空则为 $t_2$，论证相同。按 $R_i\le t_4$ 与 $R_i>t_4$ 分开求和即可。

第三部分每次将 (4) 乘回分母，最多两次。若原间隙不空，仍指定各对最靠近它的一端，则 $B_J(E_1)B_J(E_2)\lesssim B_I(E)$，与 (6) 前的切分相同，允许 $R_i$ 位于端点。原间隙为空时直接用 (2)。全部去完后为已证的空表式。故 $m_I(E)=0$ 的情形所需常数至多
$$
                       C_0+C_0\epsilon C_*^2 ,
$$
$C_0$ 与层数及 $\epsilon$ 无关。先固定 $C_*\ge2C_0$，再缩小 $\epsilon_0$ 使此式及 (6) 都不超过 $C_*$，即完成归纳。

上式处理的是径向分离的偶极表。一个半径上有多枚互相很近的偶极，以及外标签与未删偶极重合的情形，尚需另作处理。
