# 两动点在原混合矩和原半宽权下的强距离

**研究推导，待复核。** 三维临界自由 XY。采用[共同报告链](../analytic/mobile.md#距离及窗口)，$p_j,q_j$ 分别对应时刻 $t+j\ell,s+j\ell$，两者趋于同一不动磁聚点 $Q$。允许任意非磁物理荷。$d_j=d_{\rho,a}(p_j,q_j)$ 取[两份真实律的混合矩](../analytic/duality.md)，任意固定 $1<\rho\le2$，$a\ge4$。$\Delta x,\Delta u$ 仍是[对称磁三次检测柱](twin.md#结论)的两项。选取[小胞平均](volume.md)允许的实际链。

## 结论

给定任意 $0<\eta<1/4$、$C_f>0,\gamma_f>0$。可取固定较高表、足够大的 $C_{\rm in}$ 和足够小的 $\lambda>0$。设 $d\to0$，$L=\log(e/d)$，
$$
          d_j\le d e^{\lambda|j|}\quad (|j|\le C_{\rm in}L).
$$
两侧在所需固定倍的对数窗口内均趋于同一 $Q$，使用同一真实通道，两侧访问深度除以 $L$ 趋于无穷。用各自的同一类型实际表，令
$$
    \Delta_*=\max\{\|(1-\Pi)\mathbf Z_s\|_{\eta_a},
                       \|(1-\Pi)\mathbf Z_t\|_{\eta_a}\},\qquad
      d_*=\max\{d,\Delta_*^{(2-\eta)/\rho}\},\quad L_*=\log(e/d_*).
$$
则存在固定 $c>0$，有
$$
 \boxed{\quad
      d_{\rho,a}(p_j,q_j)\le
          C e^{\gamma_f|j|}\big(|\Delta x|+d_*^{\,1+c}\big)
                         \quad (|j|\le C_f L_*).
            \quad}                                                   \tag{1}
$$
输入输出用**同一矩、同一半宽权**。特别若当前层取得上述 $d$ 的固定正比例，
$$
                d\le C\left(|\Delta x|+\Delta_*^{(2-\eta)/\rho}\right).
                                                                    \tag{2}
$$
对固定 $j$ 及有限柱的响应还可用[只付一侧非中性距离](twin.md#结论)的更高精度。两侧都在运动时，此处正幂只须使用一侧的低层矩阵，真实稀有事件的乘积则在两侧分别使用。

## 选取共同幂

以下证明内将 $d_*,L_*$ 记为 $d,L$。由
$$
           \rho/(2-\eta)>\rho/2
$$
可选 $\eta_0>0$，使窗口内两侧的全部 $\Delta$ 及两向真空坐标连同指数尾都小于 $d^{\rho/2+\eta_0}$。确实先按此严格不等式留出余量，所用窗口倍数选完后取 $\eta_a$ 充分小，用[时间偏移重标](reserve.md#用一枚附加磁词读出梯度)和[真空坐标的实际上盖](scalar.md#结论)。只用所需的固定倍 $L$。取
$$
        0<y<\min(1/100,\eta_0/10),\quad
        x=y/4,\quad H=b^{\lceil x\log_b(1/d)\rceil},\quad
                              R=\lfloor d^{-y}\rfloor .
$$
按[两向乘积式 (1)](both.md#结论)预留足够高的幂，使 $H^{1/2}$ 及 $R/H^2$ 这两种倍率都只付 $O(d^{10})$。各处所需的较高带、正转移及 $\eta_0$ 均在确定低层模板、报告倍率之前选定。再取固定
$$
       0<\epsilon_0<\min(1/80,\eta_0/8),\qquad
       0<10\xi<\epsilon_0(\rho-1) .
$$
以下用[真实响应的体积上盖 (4)](volume.md#真实响应的体积上盖)及其上游的 $\xi$。相应扩表也在确定步倍率以前做。

令 $K=\lceil C_* L\rceil$ 为[两种势代表](twin.md#传递势差并分开两种余项)使用的窗口，取 $C_*$ 充分大。可要求 $|j|\le K/16$ 盖住下文所有中心和向粗的覆盖层，向细端再留 $\lceil x\log_b(1/d)\rceil$ 步。预留 $C_{\rm in}>2C_*$，最后取 $\lambda$ 充分小。特别可在本窗用 $d_i\le d^{1-1/100}$。取[低系数的折扣峰](twin.md#中央部分的磁响应) $A$，该证明已给
$$
                     A\le C\big(|\Delta x|+d^{\rho-5\xi}\big).
                                                                    \tag{3}
$$
其中 $\gamma<\gamma_f$ 可任意小，且可要求 $\gamma\rho<\log b$。

## 两侧同时作真实整盒比较

记 $k=\lceil x\log_b(1/d)\rceil$。对 $|j|\le K/16$ 先到第 $j-k$ 层比较两份实际律 $p,q$。用[未配准的整盒似然检验 (2)](../precision/input.md#共同上盖)，$\Lambda=B_{8R}$。仍有
$$
  \begin{aligned}
      |g_\Lambda|&\le C\left(d^{1/3}+\mathbf1_O+
                           \sum_{i\in I}V_i+\mathbf1_N\right),\\
         p(V_i)+q(V_i)&\le d^{2/5},\qquad
           (p+q)(O)\le d^{1/5},\qquad (p+q)(N)\le d^{10}.
  \end{aligned}                                                       \tag{4}
$$
$V_i$ 只读中心 $i$ 的半宽 $C L^8$ 表，$I\subset B_{4R}$，$O$ 只读 $B_{2R}$ 外。以下核对取消不动参照和允许折扣的两项改动。

* 对两侧分别取[真实相邻势](../analytic/commute.md)和[地方支配下界](../trial/bound.md)，各自也有[同一律的两表自比较](../trial/orbit.md#一侧两份典型样本)。在 $q$ 上相对势去常数及平移差以后的代表，按[实际系数上盖](twin.md#传递势差并分开两种余项)和第一份核几何和，有某个 $s'>1$ 的 $O(d^{1-1/100})$ 上盖，可先将 $\lambda$ 取得更小以吸收常数。平移差三个原函数有截断误差 $C d^{-C}e^{-c n}$。确实它们仅来自[各层的换律及补读平移差](../analytic/couple.md#把每一步误差取到近二次)，每层函数已有此尾。整块传递后按[只保留一张面](../trial/flux.md#势的分解)重排，一次终端预测保留同型尾，$b^{2(2K)}$ 及各处层数只增大负幂。所有后续截幅误差都留在小代表内。由原相对势减去这三个差，小代表自身也有同型空间尾。这里平移差的代表无须小。
* 因而[在有限表消去平移差](../trial/flux.md#在有限表上准确消去平移差)及[同外圈检验](../trial/pair.md#三种检验)均可用。取检验阈值 $d^{1/2}$ 和截断半宽 $\lceil L^2\rceil$ 上方的首个奇整数。各处局部费用至多 $C(1+L)^C(d^{(1-1/100)\rho}+d^{(1/2-1/100)s'})$。整盒 $g_\Lambda$ 的 $\rho$ 次矩至多 $C(1+L)^C R^3 d^{(1-1/100)\rho}$，由[稀疏补读 (2)](../equator/sparse.md#结论)及向粗端相应的固定倍 $L$ 余量得到。故外圈、地方项及剩余的 $C R^3 d^{1/2}$ 满足 (4)。这些检验对 $\rho=2$ 一样成立，没有用依赖 $\rho<2$ 的不动参照估计。

将第 $j$ 层任一半宽 $d^{-x/2}$ 的 $0\le F\le1$ 拉回 $j-k$。在每处局部费用前[擦去固定个末层字母](../precision/ratio.md#证明)，得到 $F_i^+\ge F$，在任一侧 $P$ 下 $P(F_i^+)\le C P(F)$，且祖先与 $i+B_{2H}$ 互离。$F$ 的全部祖先在 $B_{C H d^{-x/2}}$。因此在两边各用上述[真实乘积式](both.md#结论)，
$$
   \begin{aligned}
           P(F V_i)&\le C L^2
                   \big(P(F)d^{2/5}+d^{10}+d^{\rho+2\eta_0}\big),\\
       P(F\mathbf1_O)&\le C L^2
                   \big(P(F)d^{1/5}+d^{10}+d^{\rho+2\eta_0}\big).
   \end{aligned}
$$
前者以 $V_i$ 为内端，后者以 $F$ 为内端。按 $p-q=(p+q)g_\Lambda$ 与 (4) 合并，$R^3\le d^{-3y}$，即有
$$
        |p_j(F)-q_j(F)|\le d^{1/8}(p_j(F)+q_j(F))
                                           +d^{\rho+\eta_0}.
                                                                    \tag{5}
$$
取 $g_{j,n}$ 正负尾的指标，记 $\mu_{j,n}=(p_{j,B_n}+q_{j,B_n})/2$。对 $n\le d^{-x/2}$ 由此有
$$
       \mu_{j,n}\{|g_{j,n}|>d^{\epsilon_0}\}
                                      \le C d^{\rho+\eta_0-\epsilon_0}.
                                                                    \tag{6}
$$

## 在原矩取回体积上盖

先令 $n\le C_0 L$。好集指 (6) 的补集。在好集上置 $h=p_{j,B_n}/q_{j,B_n}-1$，有 $|h|\le 4d^{\epsilon_0}$。用[真实响应密度 $H_{j,n}$ 的两式](volume.md#真实响应的体积上盖)，将好集分成 $|h|\le 2|H_{j,n}|$ 及其余。前者直接以二阶上盖，后者有 $|h|^\rho\le C d^{\epsilon_0(\rho-1)}|h-H_{j,n}|$。故
$$
 \begin{aligned}
         d_{\rho,B_n}(p_j,q_j)^\rho
         \le{}& C(1+n)^{7\rho/2}(A e^{\gamma|j|}+d^3)^\rho\\
            &+ C(1+n)^C d^{\rho-3\xi+\epsilon_0(\rho-1)}
                                 + C d^{\rho+\eta_0-\epsilon_0}.
 \end{aligned}                                                       \tag{7}
$$
此步不用实际密度自身的高于二阶矩。由 (3) 和指数预留，可取固定 $c>0$ 使对 $n\le C_0 L$ 有
$$
    d_{\rho,B_n}(p_j,q_j)
           \le C (1+n)^{7/2}e^{\gamma |j|}
                               (|\Delta x|+d^{1+c}).               \tag{8}
$$
$C_0$ 可任意大固定，幂 $c$ 不需依赖它。

取 $|j|\le C_f L$。若 $n>d^{-1}$，折扣后的距离直接小于 $d^4$。若 $C_0 L<n\le d^{-1}$，用[稀疏补读 (1)](../equator/sparse.md#结论)，起始覆盖半宽 $h=\lceil C_1 L\rceil$，$C_1$ 足够大使每一处指数尾小于 $d^{4\rho}$。只需共 $O(L)$ 层，已在上述窗口。每层半宽 $C_b h$ 上用 (8)，$C_0$ 先取大于 $2 C_b C_1$。第 $l$ 层的个数按 $(n/(b^l h))^3$ 上盖，到末层该数仍有固定正下界。因此
$$
      d_{\rho,B_n}(p_j,q_j)^\rho
              \le C (n/h)^3 h^{7\rho/2}
                     e^{\gamma\rho |j|}(|\Delta x|+d^{1+c})^\rho .
$$
因 $a\ge4$，$3/\rho<3$，与 (8) 合并即为 (1)。若 $d_0$ 达到原上盖的固定比例，用 $d_*^{1+c}\le d^{1+c}+\Delta_*^{(2-\eta)/\rho}$，吸收原来的超一次项得到 (2)。没有在访问内部先假定任何固定的磁参照律。
