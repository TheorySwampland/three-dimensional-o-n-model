# 用条件选择概率保住真首达点的层数

**研究推导，待复核。** 沿用[首越高度的整体变差](../onset/front.md)及[初图的跨盒范数](cost.md)。在读到一个格点以前，给定整桥迟早访问该点，跟踪它最终被选为首越点的概率。把这个数作为切口权，能在转到初图后保留“每层至多一个点”，损失一个对数。以下先在有限图证明。

## 选择比例

取一条真桥的概率法 $\mathbb P$，$\mathcal F_t$ 为截至 $t$ 的步列与实际时间，含起点和事先抽取的资料。终止以后保持不变。固定有限候选集 $B$，对 $y\in B$ 写 $\tau_y$ 为第一次到达 $y$ 的时间，未到取无穷，$E_y=\{\tau_y<\infty\}$。给定整桥后有
$$
               0\le H_y\le\mathbf1_{E_y},
                   \qquad \sum_{y\in B} H_y\le L .
$$
允许还在首访后才知道 $H_y$。令
$$
         e_t(y)=
       \frac{\mathbb E[H_y\mid\mathcal F_t]}
            {\mathbb P(E_y\mid\mathcal F_t)},\qquad
         e^*(y)=\sup_{0\le t<\tau_y} e_t(y).
$$
分母为零时取零，空集上确界取零。在 $\mathbb P(\cdot\mid E_y)$ 下，$e_t(y)$ 是 $[0,1]$ 中的鞅。可先取有理时刻，在通常增广下取右连续版本。实际使用切口只要求对 $dt$ 几乎处处成立。

于是无需知道访问概率有多小，就有
$$
 \boxed{\qquad
             \mathbb E\sum_{y\in B}\mathbf1_{E_y}e^*(y)
                    \le L(1+\log_+(|B|/L)).
             \qquad}                                               \tag{1}
$$
确实在上述条件法用非负鞅极大不等式，对每个 $u>0$ 有
$\mathbb P(E_y,\ e^*(y)>u)\le \mathbb E H_y/u$。
求和后从零至一积分 $\min(|B|,L/u)$ 即得。

## 在物理前缀上切口

取三维最近邻、零场、固定 $N=3,4$，在偶周期磁化率端点。记号沿用[后段筛选 (1)](../onset/future.md#当前表与实际访问)。设 $0\le H_t(y)\le\mathbf1_{\{t<\tau_y\}}H_y$。对任意非负的前缀权 $b_t(y)$，有
$$
 \begin{aligned}
 &\mathbb E\int_0^\tau dt\sum_{y\in B}
   b_t(y)H_t(y)\frac{q_t(i)}{h_t}\left|\partial_t F_{q_t}(y,f)\right|\\
 &\qquad\le C\,\mathbb E_{\rm ang}\int_0^\tau\frac{dt}{q_t(i)}
         \sum_{y\in B} b_t(y)\mathbf1_{\{t<\tau_y\}} e_t(y)
                                    A_{iy}T_y^+(t),\qquad i=I_t .
 \end{aligned}                                                       \tag{2}
$$
两个概率法在物理桥上的边际相同，$\mathbb E_{\rm ang}$ 另保留初图平面平方振幅 $a$。$A=G_a$。$e_t$ 由**物理**前缀算出，不读取 $a$。

证明只需先将左侧的 $H_t(y)$ 放大成 $\mathbf1_{\{t<\tau_y\}}H_y$。其余因子由当前资料决定，故再将 $H_y$ 等价替为 $e_t(y)\mathbf1_{E_y}$。在 $t<\tau_y$ 时，$q_t(y)=1$，且 $E_y$ 要求后段真实访问 $y$。用所引后段筛选式，权取 $b_t(y)\mathbf1_{\{t<\tau_y\}}e_t(y)$ 即得。这里未在预知首越结果的条件下作振幅正关联。

## 代入首越

取[高度与覆盖](../armmass/record.md#高度与覆盖)的独立扰动高度 $F$，沿用[整体变差的定义](../onset/front.md#按档的估计)，包括大盒 $B=Q_{CR}$、端窗和概率归一、入点 $y_s$、时间 $\tau_s$ 及距离档 $L$ 上的 $Z_L$。只取高度 Lipschitz 常数至多二的情形。将高度轴分成长 $L$ 的区间 $J$，在每区间以
$$
          H_y=\frac12\int_J
          \mathbf1_{\{s\text{ 成功},\,0<\tau_s,\ y_s=y\}}\,ds
$$
使用 (1)–(2)，其中只积分原来范围内的高度。一次真入点的可用高度总长至多二，$\sum_y H_y\le L/2$。首越若在 $y$ 则 $\tau_s=\tau_y$，所以在时刻 $t$ 的筛选恰由 $\mathbf1_{\{t<\tau_y\}}H_y$ 给出。

记 $V$ 为整桥去重迹。在任意 $2\le q<\infty$ 及 $t'=q/(q-1)$，定义
$$
           U_L=\max_D
               \|A^{D,L}\|_{q\to t'}\,|D\cap V\cap B|^{1/q}
$$
其中 $D$ 跑遍边长 $10L$ 的盒，$A^{D,L}$ 限在 $D\cap V\cap B$ 且距离在 $[L,2L)$ 的项。则对于任给 $M>0$，
$$
 \boxed{\qquad
    \mathbb E Z_L\lesssim_M
      (\log(2R))^{12}L^{1/q-1}
                   (\mathbb E_{\rm ang}U_L^{t'})^{1/t'}+R^{-M}.
       \qquad}                                                       \tag{3}
$$
确实 (2) 中仍保留整体变差证明中的全部前缀限制。对固定 $J$，按该证明覆盖所有 $i$，只需 $O_M(\log^{10}(2R))$ 座盒。每个盒的所有配对 $i,y$ 都落在相应的 $D$ 内。放大 $T_y^+(t)\le1$，用 $e^*$，对 $dt/q_t(i)$ 积分，在最大对数时间 $O_M(\log(2R))$ 时每盒付
$$
    C_M\log(2R)\,\langle\mathbf1_{D\cap V\cap B},A^{D,L} e^*\rangle
       \le C_M\log(2R)\,U_L
                    \left(\sum_{y\in V\cap B} e^*(y)\right)^{1/q}.
$$

例外如原证明由覆盖尾界及单点对数时间尾界支付。取期望用 Hölder 及 (1)，再乘 $O_C(R/L)$ 份和 $1/R$，即得 (3)。各 $J$ 可使用不同的选择比例，无需控制其联合最大值。

## 条件指数

先取热力学极限再看大 $R$。[初图跨盒范数 (2)](cost.md#结论)的条件下，$U_L\lesssim_* L^{p/q}$，其中 $p=\limsup_r\log_r(r^3 b_r)$，$\lesssim_*$ 可失任给小幂 $R^\epsilon$。例外可取任给负幂。用[六面上界](../onset/landing.md#临界应用)在大多项式盒外截断，如整体变差原文。故
$$
                  \mathbb E Z_L\lesssim_* L^{(p+1)/q-1}.            \tag{4}
$$
更一般地，若 (3) 的跨盒范数单独允许 $L^\sigma$ 的损失，右端指数再加 $\sigma$ 即可。

一般计费下，存在 $p+1<q\le3$ 且 $q\le1+(3-p)/(9(p-1))$ 的条件为
$$
                     1<p<1+\frac{\sqrt{43}-5}{9}.
$$
例如 $p=9/8$ 时取 $q=8/3$，(4) 指数为 $-13/64$。这里仍假设该参数有初图二范数的小幂界；[初末角表](midpoint.md)的相应输入只到严格不等号一侧。以上转移未给出首达时磁分母的上界，亦未将物理前缀的正关联比较扩至 $N\ge5$。
