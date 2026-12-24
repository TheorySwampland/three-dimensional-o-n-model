# 条件四荷流的直达项与分流后的余图

**研究推导，待复核。** 用[两窗角流](ward.md)的记号。以下先在任意有限图上证明，零场、单位球面、铁磁，固定有限 $N\ge2$。令 $P=z_o^k$，$p,q,W$ 为非负窗，$A(W)>0$。设
$$
     \mu_j=\frac{\langle P\bar z_q^j\bar z_W^{k-j}\rangle}{k!\,A(W)},
       \qquad L=1+\mu_1,\qquad
     B(t)=A(W+tq)/A(W)=\sum_{j=0}^k\binom kj\mu_jt^j .
$$
所以 $\mu_0=1$，$\mu_1=\lambda(q)$，由负实根 $\mu_j\le\mu_1^j$。按[共同时间](../traceaxis/active.md#普通链的绝对时间)取 $k$ 条从 $o$ 出发的指定桥，前 $j$ 条到 $q$，其它到 $W$。按总质量归一为概率 $\mathbb P_j$，读完桥的余图记作 $\Gamma$。这里的 $q$ 始终是端窗，余图半径另计。下标 $\Gamma$ 的读数都在余图上，含实际半径。零权的条件期望乘上零时取零。

## 直达磁矩

设 $p\le q$ 且 $V(q,W+q)\le C$。有
$$
   \boxed{\quad
     \binom kj\mu_j\,\mathbb E_j[V_\Gamma(p,p)^n]
              \le n! C^n B(1),\qquad n\ge1 .
   \quad}                                                          \tag{1}
$$
尤其
$$
          \mathbb E_0 V_\Gamma(p,p)\lesssim_{k,C}1+\log L .
$$
对固定阶 $\ell\ge1$，还可得
$$
      \big\|V_\Gamma(p,p)\big\|_{L^\ell(\mathbb P_j)}
              \lesssim_{k,C} \ell+\log(B(1)/\mu_j).
$$
后一式在 $\mu_j>0$ 时使用，在 (1) 取 $n=\lceil \ell+\log(B(1)/\mu_j)\rceil$ 即可。

为证，令
$$
       D_n(t)=
       \frac{\langle P z_p^n\bar z_{W+tq}^{k+n}\rangle}
                        {(k+n)!\, A(W)} .
$$
固定反端 $W+tq$ 后用[同号逐枚上界](../reconnect/pin.md#钉点后的同号源)，得
$$
                   D_n(t)\le V(p,W+tq)^n B(t)\qquad(t\ge0).
$$
考察 $D_n(1)$ 的正配对。在全部正端同接 $W+q$ 时，$k+n$ 个给定正标签各自通向一枚指定反标签，恰好抵掉分母的阶乘。保留 $k$ 条旧桥中 $j$ 条到 $q$ 且 $n$ 条新桥都到 $q$ 的项，把新桥的反端再限为 $p$，得下界
$$
        \binom kj \mu_j\,\mathbb E_j\!
                     \left[\langle |z_p|^{2n}\rangle_\Gamma/n!\right].
$$
余图上 Jensen 即给 (1)。此证也允许先补任意固定数目 $m$ 的 $p\to W$ 旧桥，仍只用原来的 $A(W)$ 作分母。具体地，对这些桥和原来 $k$ 条桥组成的未归一表
$$
   d\nu_{j,m}=\mu_j\,d\mathbb P_j\,d\Pi^\Gamma_{(p\to W)^m}
$$
有
$$
      \int V_{\Gamma'}(q,q)^n\,d\nu_{j,m}
                \le n! C^{m+n} B(1),\qquad
      \int d\nu_{j,m}\lesssim_{k,m,C} L^j .                        \tag{2}
$$
$\Gamma'$ 是全部旧桥之后的图。第一式将 $n$ 条新桥都从 $q$ 发出，和 $m$ 条 $p$ 起桥一起用同号逐枚上界。第二式取 $D_m(1/L)$ 上界，只保留原来 $k$ 条桥中 $j$ 条到 $q$，并且 $m$ 条 $p$ 起桥都到 $W$ 的项。

## 端点分流后的相对公式

沿一列图和窗，除上述上界外假设
$$
           S_W(p,p)\to0,\qquad L\to\infty .
$$
对一切固定 $j\le k,\ n\ge1$，有
$$
  \boxed{\quad
    \frac{\mu_j}{L^j}
        \left(\mathbb E_j
             \frac{\langle z_p^n\bar z_W^n\rangle_\Gamma}{n!}
                                         - V(p,W)^n\right)\to0 .
  \quad}                                                           \tag{3}
$$
尤其 $j=1$ 时可直接撤去括号外的因子。$\mu_j\asymp L^j$ 时亦可撤去。这里没有要求 $\mu_k$ 与 $L^k$ 可比。

对每个固定 $t\ge0$，由 $S_{W+tq/L}(p,p)^{1/2}\le S_W(p,p)^{1/2}+(t/L)V(p,q)$ 及[任意固定数目同号标记后的相对误差 (2)](coefficient.md#一个带号方向)，
$$
               D_n(t/L)=V(p,W)^n B(t/L)+o(1).
$$
次数有界，可取 $t^j$ 系数。在左边，若 $j$ 条去往 $q$ 的桥都从 $o$ 发出，所得项正是
$$
          \binom kj\frac{\mu_j}{L^j}
                   \mathbb E_j\frac{\langle z_p^n\bar z_W^n\rangle_\Gamma}{n!}.
$$
其余每项有 $1\le l\le\min(j,n)$ 条 $p\to q$，先读其它桥，权为 $L^{-j}d\nu_{j-l,n-l}$ 乘固定组合常数。再读这 $l$ 条桥的质量至多 $V_{\Gamma'}(q,q)^l$，用到 $p\le q$ 及同号逐枚上界。按 (2) 对固定 $a>k+1$ 作 Hölder，费用至多
$$
           C_{k,n,a}\,L^{-j} (L^{j-l})^{1-1/a}(L^k)^{1/a}
                     =o(1).
$$
这里可取整数 $a$，常数也依赖普通响应上界。逐系数比较给 (3)。

## 两窗角流的应用

取[两窗角流 (3)](ward.md#两个半径)的实心形和二荷振幅匹配列 $r\ll s$，固定 $C_0>2$。改用
$$
          W=h_s/\sqrt r,\qquad p=\sqrt r\,p_{C_0r},\qquad
          q=h_r/\sqrt r,\qquad P=z_0^k .
$$
此时 $\mu_1$ 是原规范的 $\lambda(h_r)$。若它趋于无穷且 $\lambda(h_{C_0r})=O(\mu_1)$，则
$$
     \begin{aligned}
       \mathbb E_0 V_\Gamma(p,q)&=O(1+\log L),\\
       \mathbb E_1\frac{\langle z_p^n\bar z_W^n\rangle_\Gamma}{n!}
                                      &\longrightarrow 1 .
     \end{aligned}                                                  \tag{4}
$$
第一行在 (1) 以 $p+q$ 为两枚内窗，利用 $\lambda(p+q)=O(\mu_1)$。第二行不需要 $p\le q$，可将 (2) 第一式右边的 $B(1)$ 换为 $A(W+p+q)/A(W)\lesssim L^k$，并把该式左边的 $q,q$ 换为 $p+q,p+q$。第二式保持原样；在 (3) 的最后一步把 $p\to q$ 用 $p+q\to p+q$ 上控即可。其它假设由该页的两窗比较满足。若只看 (4) 第二行且 $p\le C q$，也无需增加关于 $\lambda(h_{C_0r})$ 的假设，只需对 $p$ 重新乘常数。

因此 $T(p,q)$ 中 $p\to q$ 的直达项为 $o(L)$，而穿过两组端点的另一项恰为 $k\mu_1\mathbb E_1 V_\Gamma(p,W)\sim k\mu_1$。这些估计在原图上取热力学极限时可先固定全部尺度，按正配对计算，涉及 $\Gamma$ 的读数也可只取有限盒上下极限。仍需将分流的历史接回 $k$ 条远臂，或给出[两窗角流 (5)](ward.md#真实通量与待证的一侧界)的其它证明。式 (3) 是条件期望的结论，没有把绝对值放到历史平均内。
