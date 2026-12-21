# 弱场探针的一阶矩集中在小概率的访问表上

取[场腿探针](probe.md)的齐次场 $H=h\mathbf e_1$、$i=0,\ t=s$。在三维最近邻模型固定 $2\le N<\infty$、有序点 $\beta=e^s$。先取边长 $L$ 的偶环面，随后先令 $L\to\infty$，再令 $h\downarrow0$。记
$$
       \Phi=\Phi_{0,s},\qquad M=\mathbb E_{P_H}\Phi,\qquad
           dP_H^\dagger=(\Phi/M)\,dP_H,\qquad R=h^{-1/2}.
$$
$M$ 在该次序下趋于 $m>0$。下文为研究证明，待复核。

## 两份图律的分离

对任意 $\varepsilon>0$，存在 $c_\varepsilon>0$ 使
$$
 \boxed{\quad
       \liminf_{h\downarrow0}\liminf_{L\to\infty}
         P_H^\dagger\{\Phi/M\ge\exp(c_\varepsilon R)\}
                                    \ge1-\varepsilon .
       \quad}                                                       \tag{1}
$$
所以对每个 $0<q<1$，
$$
            \limsup_{h\downarrow0}\limsup_{L\to\infty}
                        \mathbb E_{P_H}(\Phi/M)^q=0 .                \tag{2}
$$
特别 $\Phi\to0$ 在原律下依概率成立。在任意 $b(h)\ge1$ 满足 $\log b(h)=o(R)$ 时，仅保留 $\Phi\le b(h)$ 的部分甚至把 $\Phi$ 截到 $b(h)$，所剩一阶矩都趋零。这个结论讲的是一阶矩本身落在何处，不能由[高阶矩的体积指数](probe.md#定理)直接推出。

## 删除从场腿出发的一条链

按图中的场腿数乘权，等概率选一枚腿并将其平移到原点，沿开链走至另一枚腿，得到[场腿取根律](occupation.md#定理) $\Pr^\circ$。删去该链的全部格边和两枚场腿，保序压紧。剩余图的边缘律就是 $P_H^\dagger$。事实上指定原点的一枚腿给因子 $h$，改为第一轴标签后总质量为 $M$，再抽去链正是[探针公式 (2)](probe.md)。给定路径 $\gamma$，剩余图的每点分母变为 $D_{N+2v_x(\gamma)}(n_x)$，其它相对权不变。

仍取[匹配边读数 (2)](detector.md#一个有界且条件中心化的读数) $F_e$，在**剩余图**上算。原律 $P_H$ 中的二步环条件公式与无场完全相同，点度中包括场腿。按 $P_H^\dagger$ 先给定被删路径，再给定抽掉匹配边二步环后的剩余图，各匹配边的零环指标仍条件独立。写剩余图去掉这些二步环后的点配对数为 $a_x$，则 $F_e$ 的条件均值为
$$
           q(a_x+v_x,a_y+v_y)-q(a_x,a_y),\qquad e=xy .              \tag{3}
$$
处处非负。若两端删链以前的配对数至多为 $K$，则 (3) 至少为 $b_K(v_x+v_y)$。以下挑选的是有足够多低度访问的路径，不要求被删路径无自交。

## 大部分长度能被一个扩散尺度的盒读到

给定任意小 $\eta>0$。由[长度和路径极限](wiener.md#定理)，可取常数 $a>0$ 足够小、$A$ 足够大，使在上述次序下以至少 $1-\eta$ 的下极限概率，路径有至少 $aR^2$ 步且留在 $Q_{AR}$。这里 $Q_l=[-l,l]^3\cap\mathbb Z^3$。实际只用长度指数律和路径紧性。

以 $n_x^{\rm all}$ 表示删链前的配对数。对路径沿途的坏访问有
$$
 \mathbb E^\circ\sum_{j=0}^{\ell}
      \mathbf1_{\{\max_{y:\ |y-x_j|_1\le1}n_y^{\rm all}>K\}}
   =\frac{2}{hM}\mathbb E_{P_H}
        \left[n_0^{\rm open}
          \mathbf1_{\{\max_{|y|_1\le1} n_y^{\rm all}>K\}}\right].      \tag{4}
$$
每条开链有两个起始方向，按空间平移平均即得。固定 $0<h\le1$ 时局部点度的指数矩有与体积和 $h$ 无关的界，因可放大接触这些点的场及边强再比较配分。$M$ 在给定极限下有正下界。于是选 $K$ 足够大，使坏访问数超过 $aR^2/2$ 的上极限概率至多 $\eta$。

取 $\mathcal M_R$ 为一点在 $Q_{AR}$ 的匹配边，至多 $C_A R^3$ 条。以上两事件同时成立时，(3) 的和至少为 $b_K aR^2/2$。该和仅依赖去环后的剩余图与路径。即使挑事件时读了二步环数，也已推出**条件均值之和**达到此下界的概率下极限至少 $1-2\eta$。

## 由读数转成似然比

置 $E=\{\sum_{e\in\mathcal M_R}F_e\ge b_K aR^2/4\}$。由两种条件独立性及 Hoeffding 界，
$$
       P_H(E)\le e^{-c R},\qquad
       \liminf_{h\downarrow0}\liminf_{L\to\infty}
                         P_H^\dagger(E)\ge1-2\eta .
$$
$c>0$ 可依赖 $\eta$。因 $P_H^\dagger(E,\Phi/M<e^{cR/2})\le e^{-cR/2}$，得到 (1)。注意 $E$ 可读配对，最后的似然比却只读配对数表。对 (2)，在似然比至少 $e^{c_\varepsilon R}$ 的地方，原律下 $q$ 阶矩至多 $e^{-(1-q)c_\varepsilon R}$。补集用 Hölder，至多为该补集在 $P_H^\dagger$ 下的概率的 $q$ 次幂，最后令 $\varepsilon\downarrow0$。截断的一阶矩用同一分割，在大值集上另用 $P_H(\Phi/M\ge e^{c_\varepsilon R})\le e^{-c_\varepsilon R}$ 即可。
