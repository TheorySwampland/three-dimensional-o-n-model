# 不删端窗的两弱端检验

**有限图推导，待复核。** 沿用[任意两弱端](direction.md#结论)的有限零场铁磁 XY 图列。实际平方半径 $a$ 可不等，$W=z_F$，$F\ge0$。仍只要求
$$
                \langle |W|^2\rangle,\quad
                \langle |W|^4\rangle\longrightarrow1 .
$$
给任意非负的两弱端 $w,w'$，置
$$
 \begin{aligned}
     g&=V(w,w'),\quad P=V(w,F),\quad P'=V(w',F),\\
     H&=\langle z_w z_{w'}\bar W^2\rangle,\qquad
     L=\langle z_w z_{w'}\bar W^2 |W|^2\rangle,\\
     D&=\int [V(F,F)-V_{a-T^\gamma}(F,F)]\,d\mu^a_{w,w'}(\gamma).
 \end{aligned}
$$
所有量均非负。$H,L$ 用**完整**的原窗，不需判断删点集合。$w,w'$ 可以是确定的格点。这里 $D$ 已包括桥的未归一质量。

## 结论

若 $D=o(g+H)$，则
$$
              \boxed{\qquad L\ge\tfrac32 H-o(g+H).\qquad}          \tag{1}
$$
特别地，对任给固定 $\delta>0$，若 $H\ge\delta g$，$L\le(3/2-\delta) H$，则原 $w$ 到 $w'$ 桥有至少 $c_\delta$ 的概率使 $F$ 自配降到 $1-c_\delta$ 以下。还可将各项取共同非负混合，同时混合不同图、不同窗和不同弱端。要求混合中每一图的两磁矩一致趋于一，(1) 中的 $o$ 此时针对混合以后的分母。若分母为零则相应的不等式平凡。

## 两条臂共用末图

记 $J=\|\Pi_{wF,w'F}\|$，$J_1$ 为同一份测度在两臂后读末图 $V_q(F,F)$ 的未归一均值。按正负各两或三枚的全部配对，
$$
                   2J=H,\qquad 6J_1=L .                            \tag{2}
$$
确实每个负端相同，正端的编号各自保持不变。若先读 $\gamma:w\to F$，写 $q_\gamma=a-T^\gamma$，再读 $w'$ 到 $F$，后者和最后新增的一对给
$$
       J_1=\tfrac12\int
                \langle z_{w'}\bar W |W|^2\rangle_{q_\gamma}
                                              \,d\mu_{w,F}^a.
$$
条件 XY 的角度 Ginibre 给
$$
 \begin{aligned}
          2J_1
            &\ge\int V_{q_\gamma}(w',F)V_{q_\gamma}(F,F)
                                              \,d\mu_{w,F}^a\\
            &\ge V(F,F) J-P' D(wF;FF) .                            \tag{3}
 \end{aligned}
$$
最后一项用[三种损失](direction.md#三种配对的损失)的记号，即 $w$ 到 $F$ 的桥对 $F$ 自配的未归一损失。这里用到了 $V_{q_\gamma}(w',F)\le P'$。

按该页 (9)，
$$
                      (P P'-J)^2\le C D(g V(F,F)+2P P') .
$$
因 $D\le g V(F,F)$，得到 $P P'\le C'(g+H)$。故 $D=o(g+H)$ 时还有
$$
                       P P'=J+o(g+H).                            \tag{4}
$$

## 只在证明里用一次删点

以[该页的初图选择](direction.md#先做一次普通行修剪)取 $f=F\mathbf1_R$，不再归一，$p=V(w,f),\ p'=V(w',f)$。必有
$$
                         p p'=o(g+H).                              \tag{5}
$$
否则沿一子列 $p p'\gtrsim g+H$。该页 (6) 使 $g\gtrsim p p'$，再由该页 (2) 就有 $D\gtrsim g\gtrsim g+H$，矛盾。

由[同一损失的交叉上界 (8)](direction.md#三种配对的损失)，
$$
     D(wF;FF)\le p V(F,F)+ P V(F-f,F).
$$
乘 $P'$ 后，末项为 $o(g+H)$。交换 $w,w'$ 同理。两种方向中较小的首项至多
$$
                  V(F,F)\sqrt{p p' P P'}=o(g+H)
$$
用 (4)–(5) 即得。于是取 (3) 中较好的方向，(2) 给
$L\ge 3 V(F,F)J-o(g+H)$，正是 (1)。

对混合，只需在 $D>\epsilon(g+H)$ 的部分放弃结论，用 $L\ge0$。这一部分的 $g+H$ 总质量至多为总损失除以 $\epsilon$。取趋零够慢的 $\epsilon$，其余部分由逐图结论保留一致的小误差，否则可选一列违反 (1) 的图。对混合后的 $D$ 若有按 $g+H$ 的固定正下界，按 $g$ 归一后同样得到固定概率的损失。

此检验在同一角图上成立。尚需按所用的真实筛选控制两弱端插入后的 $H,L$。仅有无弱端时 $|W|^2$ 的集中，不能把 $L$ 直接换成 $H$。
