# 在原有孙位上消去一项参考改动

**研究推导，待复核。** 接[外端分数 (3)–(6)](../sixshell/response.md#整个前缀的恒等式)与[隐藏乘子](hidden.md)。先给一项自由修正，再列修正的上确界及支撑条件。只使用实际已有的后续记录，不为修正另加一个待激活的观察位。

## 允许的修正

沿用所引前缀 $F\subset B_i\subset F_i=(B_i,U_i)\subset G$，另有第 $i$ 项的两代输入及先决组成的 $G_i$。本节固定 $i$，先给 $B_i,Z$，省去条件记号。以
$$
 p_u=P(U_i=u\mid B_i,Z),\quad L_u=L(u\mid W_i,B_i),\quad
 R=R_{G_i},\quad R_u=R_{F_i}(u),\quad R^0=R_G .
$$
$R$ 是真实边缘对参考边缘的密度。按照[两次转移](../sixshell/response.md#对一个分支的两次转移)，$R,T_{G_i}$ 都只读 $W_i,V_{\rm ext}$ 和此前记录，即不使用 $U_i$ 的私有数。在更大的辅助隐藏域 $\mathcal H$ 上作计算，只要求它含上述变量，且给定 $\mathcal H$ 后 $U_i$ 的核仍为 $L$。可取 $\mathcal H=\sigma(B_i,Z,W_i,V_{\rm ext})$。设 $d$ 是 $\mathcal H$ 可测量，$E_P d=0$。

对逐条件选定的向量 $s(u)$，假定 $\sum_u s(u)=0$，令
$$
                          a=\frac{s(U_i)}{L_{U_i}} d .
$$
则
$$
              E_P[a\mid\mathcal H]=0,\qquad E_P[a\mid U_i]=0,
           \qquad E_P[aR\mid U_i=u]=\frac{s(u)}{p_u} E_P[dR] .
                                                                    \tag{1}
$$
先用 $L$ 积 $U_i$ 即可。故在[原递推 (3)](../sixshell/response.md#对一个分支的两次转移)中将 $h_i$ 换成 $h_i+a$ 不改变两行等式，原证明中预先乘上的旧分数也不影响等式。此处的 $a$ 不要求只读前缀和 $U_i$。

## 与当前增量相配

在[误差改写 (5)](../sixshell/response.md)中，令
$$
   C(u)=E_P[h_i(R-R_{U_i})+f(R^0-R_{U_i})\mid U_i=u],
                  \qquad \bar C=\sum_u p_u C(u).
$$
若 $\rho=E_P[dR]\ne0$，取
$$
                          s(u)=-p_u(C(u)-\bar C)/\rho .            \tag{2}
$$
由 (1)，改完后配 $\Delta_i=\tau_{F_i}-\tau_{B_i}$ 的项只剩 $\bar C E_P\Delta_i=-\bar C e_{B_i}/R_{B_i}$，这是同文 (6) 中的真实分隔项。其它各下标仍保留各自同一公式。若 $C$ 本身为常量，取 $a=0$。

总可以取
$$
        d=\operatorname{sgn}(R-E_P R)
                       - E_P[\operatorname{sgn}(R-E_P R)] ,
               \qquad \rho=E_P|R-E_P R| .
$$
此时 $|d|\le2$，$\kappa_*$ 为[共同正底](stage.md#条件核有共同正底)，有
$$
   \|a\|_\infty\le \frac{4}{\kappa_*\rho}
             E_P\big[|h_i|\,|R-R_{U_i}|
                              +|f|\,|R^0-R_{U_i}|\big] .           \tag{3}
$$
上确界及分母均在给定 $B_i,Z$ 后计算。小 $\rho$ 不能直接倒作共同常数。

一个免去该分母的充分条件是 $G\subseteq G_i$，两个小表 $F_i,G$ 都是同一对 $P,\Pi$ 在 $G_i$ 上的边缘，且
$$
                  R_{U_i}/R\le K,\qquad R^0/R\le K .
$$
这里所有表都保留 $Z$。事实上任一较小域 $D'$ 的比 $R'$ 满足 $E_P[R'/R\mid D']=1$，故对 $c=E_P R$，
$$
                  E_P|R'-c|
                       \le K E_P|R-c|=K\rho .
$$
于是当 $\rho=0$ 时 $C$ 恒为零，其余情形由 (3) 得
$$
    \|a\|_\infty\le C\kappa_*^{-1}(1+K)
                                (\|h_i\|_\infty+\|f\|_\infty).
$$
这项条件并非锥次序自动给出。尤其在回退时，旧目标的整批 $G$ 未必在新的 $G_i$ 内。此时 (1)–(3) 照旧，只有最后这个上盖需要另证。

## 隔在真壁以内的修正

令 $\mathcal E$ 是 $\mathcal H$ 中的一组资料，包含外真壁和允许的全部外部。若能选 $d$ 使
$$
        E_P[d\mid\mathcal E]=0,\qquad
        E_P[d R\mid\mathcal E]=\rho
$$
且 $\rho>0$ 只读原来的 $B_i,Z$，则 (1) 提升为
$$
   E_P[a\mid\mathcal E,U_i]=0,\qquad
   E_P[a R\mid\mathcal E,U_i=u]=
             \frac{s(u)\rho}{P(U_i=u\mid\mathcal E)} .              \tag{4}
$$
因而以后只增加上述外侧资料时，无 $R$ 的这一项仍然为零。
若给定 $\mathcal E$ 以后 $R$ 仍有条件平均绝对波动
$$
             \rho_{\mathcal E}
               =E_P[|R-E_P[R\mid\mathcal E]|\mid\mathcal E]
                           \ge\rho>0 ,
$$
只须取上节的符号函数，把居中改在 $\mathcal E$ 下，再乘 $\rho/\rho_{\mathcal E}$，即满足要求，仍有 $|d|\le2$。这个条件特别适用于 $R$ 在原来需要揭露的 $W_i$ 内部有额外自由度时。下面是一项单格的构造。

设此前尚未改变参考，$R=1$。给定 $W_i=w$ 后可达的 $U_i$ 的核为 $L_u(w)$，$p(w\mid\mathcal E)\ge\kappa_{**}>0$。[再留一代的正底](hidden.md#改动一只格的真实条件律)给后一项。在 $U_i$ 为本母格的一档时，$L$ 只通过第一代整字母 $A$ 生成，矩阵秩不超过 $|\mathcal L|^{b^3}$，严格小于 $|\mathcal L|^{b^6}$。可取一份给定 $B_i,Z$ 后确定的非零实向量 $v$，使
$$
                \sum_w L_u(w)v(w)=0\quad(\forall u),
                       \qquad \max_w|v(w)|=1 .
$$
也有 $\sum v=0$。在保留 $W_i$ 的表上作改权，采用
$$
   \frac{d\Pi}{dP}
       =1+\frac{\gamma v(W_i)}{p(W_i\mid\mathcal E)},\qquad
                        0<\gamma\le \kappa_{**}/2 .
$$
它在 $\mathcal E,U_i$ 上平均为一，不改这些资料的联合律。给定 $W_i$ 及其外部后 $U_i$ 的私有核仍不变。
这里要求 $\mathcal E$ 包含 $B_i,Z,V_{\rm ext}$ 并且 $U_i,V_{\rm loc}$ 在给定 $W_i$ 后用同一份与其余外部无关的本地核。记 $p_0(w)=P(W_i=w\mid B_i,Z,V_{\rm ext})$。在实际的 $G_i,Z$ 上，先积分掉尚未公开的外壁便得到
$$
                  R=\frac{p_0(W_i)}{p_0(W_i)+\gamma v(W_i)} .
$$
因为 $v$ 不随隐藏的 $\mathcal E$ 变化，而 $\gamma$ 固定。取 $v=1$ 或 $-1$ 的一处，再取符号相反的一处，两个 $R$ 值在一的两侧，相距至少 $\gamma/2$。给定 $\mathcal E$ 后两点的真实概率都至少 $\kappa_{**}$，故 $\rho_{\mathcal E}\ge\kappa_{**}\gamma/2$。这是不另加独立字母的一次实际改权。

这项构造还需要在多步使用中检查改权能否穿过较早的私有核转移。单次的 (4) 只对仍用同一 $R_{G_i}$ 的项成立，不保证后来再读 $W_i$ 的下代时总费用收缩。若直接又加一个独立辅助字母以制造波动，那个字母另有自己的前缀增量，上述论证没有删除该增量。
