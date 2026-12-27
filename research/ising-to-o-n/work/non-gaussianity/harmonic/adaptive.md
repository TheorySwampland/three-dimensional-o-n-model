# 真自适应观测下逐格多色的后验亏损

**研究推导，待复核。** 将[匹配的整盒报告](smooth.md)用在真实概率的自适应方案，容许精度随格距增加。相对于[有号报告](report.md)不再要求测量矩阵保锥，也不要求逐行绝对和有界。这里使用的是按观测精度修正后的标记。

## 实验及结论

三维最近邻零场单位球面、固定有限整数 $N\ge3$，偶周期磁化率端点先取该温度的周期热力学极限。假设 W，沿 $3/2<\rho<2$ 的宽二荷纪录，用[完整报告](smooth.md#设定及结论)的原始实磁列 $Y,A,v,\eta,L=\log(1/\eta)$。

取任意有限步高斯线性实验，记录 $\mathcal D$ 包括每步 $w_i=J_iY+\xi_i$，其中 $\xi_i$ 为新的独立标准实高斯，$J_i$ 可按此前记录及独立随机数选择。取
$$
         \Lambda=\sum_i J_i^\top J_i\preceq T I,\quad
         b=\sum_i J_i^\top w_i,\qquad
         1\le T\le c_0\left(\frac L{\log(2+L)}\right)^2 .
                                                                    \tag{1}
$$
$c_0$ 是充分小的固定常数。$P$ 为真实记录律，$P_*$ 为只将输入信号改成独立 $\mathcal N(0,A)$ 的参考记录律。给定相同记录，在两者下均使用下列参考后验量
$$
 \begin{gathered}
       C=A(I+\Lambda A)^{-1},\qquad m=C b,\\
       T_j(\mathcal D)=\left.\partial_u^{\otimes j}\right|_0
         \mathbb E_P[\exp\{u^\top(Y-m)-u^\top C u/2\}
                                                    \mid\mathcal D].
 \end{gathered}
$$
期望下标 $P$ 也包含真实信号。取任意确定复色标记 $|F_i|\le C_1 v_i$，记
$$
 \begin{aligned}
       g&=(I+\Lambda A) F,\qquad r=A F,\qquad Cg=r,\\
       H_F&=g^\top(Y-m)=F^\top Y+r^\top(\Lambda Y-b),\\
       Q_F&=g^\top Cg=F^\top A F+r^\top\Lambda r,\qquad
       l_F(z)=\mathbb E_P e^{z F^\top Y-z^2 F^\top A F/2}.
 \end{aligned}
$$
所有向量和张量的配对使用转置。

对任意固定 $1\le p<\infty$ 及整数 $k\ge0$，存在 $d_p,a_k>0$，对全部实验及上述确定标记一致有
$$
 \boxed{\quad
   \left\|\left(\sum_{j\ge0}\frac{(d_p/T)^j}{j!}
     \left\|T_{k+j}(\mathcal D)[g^{[k]},\cdot^{[j]}]
            -\mathbf1_{\{j=0\}}l_F^{(k)}(0)\right\|_{\rm HS}^2
             \right)^{1/2}\right\|_{L^p(P)}
                     \lesssim_{p,k}\eta^{k+a_k}.
      \quad}                                                        \tag{2}
$$
前 $k$ 根可用不同确定窗，余 $j$ 根全部留在整盒，可在记录后再收缩。特别对 $k\ge1$，
$$
 \boxed{\quad
   \left.\partial_z^k\right|_0
       \log \mathbb E_P[e^{z H_F-z^2Q_F/2}\mid\mathcal D]
          =\left.\partial_z^k\right|_0\log l_F(z)
                         + O_{L^p(P)}(\eta^{k+a_k}).
      \quad}                                                        \tag{3}
$$
可将 $a_k$ 换成该阶及以下所取各幂的最小值。固定 $j$ 时 (2) 可用 $T^{j/2}$ 乘右端，再将这份对数费用吸收到稍小的幂中。

## 从完整记录传核

对每个确定实输入 $y$，相对零输入记录律的似然为
$$
                  \mathcal L(y)=\exp\{b^\top y-y^\top\Lambda y/2\}.
$$
有逐份记录的平移恒等式
$$
      e^{z F^\top Y-z^2 F^\top A F/2}
             \frac{\mathcal L(Y-z r)}{\mathcal L(Y)}
                    = e^{z H_F-z^2Q_F/2}.
$$
由[补足精度](observe.md#为什么要平移观测信号)，对每个输入 $y$ 都可用同一个随机核由精度 $TI$ 的完整记录生成实验。先取实 $F,z$，将核用于 $Y-z r$，再取 $z=0$ 处固定次导数，最后极化即可。因此定义
$$
    Z_k(\mathcal D)=\left.\partial_z^k\right|_0
          \left(\mathbb E_P[e^{z H_F-z^2 Q_F/2}\mid\mathcal D]
                                               -l_F(z)\right).
$$
它在真实记录律中就是[完整记录 (6)](smooth.md#在真实律下除回)左侧相应随机变量的条件平均。给定格距的信号有界，指数平移的高斯核可在一次范数中求导。故由 Jensen，
$$
                 \|Z_k(\mathcal D)\|_p\lesssim_{p,k}\eta^{k+a_k}
                                                   \qquad(k\ge1).    \tag{4}
$$
给定 $\mathcal D$ 后再独立给一份 $W'=Y+\xi'$，记 $\mathcal D'=(\mathcal D,W')$，将 (1) 中常数先减半，(4) 对此新实验仍成立。$Z_0=0$。

## 新读数在真实律的矩

对 $\mathcal D'$ 的似然比 $D=dP/dP_*$，由完整精度 $T+1$ 的同一模拟及[完整报告的展开 (2)](smooth.md#设定及结论)，有某个 $a>0$ 使
$$
                       P(D>2)\le e^{-\eta^{-a}} .                   \tag{5}
$$
确实 $D-1$ 为完整密度差在参考律下的条件期望。按该处给出的两项范数分别用 Jensen，再同该页 (3) 积分即可。

给定旧记录，取可选单位 $j$ 阶张量 $B$，令
$$
      J_B=\langle B,{:}(W'-m)^{\otimes j}{:}_{I+C}\rangle .
$$
在 $P_*$ 下给定旧记录，有 $W'-m\sim\mathcal N(0,I+C)$，$0\preceq C\preceq A$。参考条件律的 $q\ge2$ 阶范数至多 $(C_2 q)^{j/2}\sqrt{j!}$。在 $P$ 下由[正矩 (1)](intensity.md#结论)及 Hölder，先有
$$
                 \|J_B\|_{L^q(P)}
                 \le e^{C_q T^\rho}(C_q T)^{j/2}\sqrt{j!}.
$$
在 $\{D\le2\}$ 上则只付参考矩的固定倍数。补集用 (5) 和 $2q$ 次粗界，因 $e^{C_{2q}T^\rho-\eta^{-a}/(2q)}\le1$，合成后得到
$$
                 \|J_B\|_{L^q(P)}
                     \le C_q^{j+1}T^{j/2}\sqrt{j!}.
                                                                    \tag{6}
$$
对夹带的独立随机种子也使用相同的条件高斯论证。

## 自由腿

先取 $k\ge1$。有恒等式
$$
 \mathbb E_P[Z_k(\mathcal D')\,{:}(W'-m)^{\otimes j}{:}_{I+C}
                                               \mid\mathcal D]
   =T_{k+j}(\mathcal D)[g^{[k]},\cdot^{[j]}]-l_F^{(k)}(0) T_j(\mathcal D).
                                                                    \tag{7}
$$
确实新增记录使 $H_F$ 多出 $-r^\top\xi'$，$Q_F$ 多出 $r^\top r$。在积掉新噪声前先撤去给定 $\mathcal D'$ 的条件期望，则指数改权把 $W'-m$ 的均值改成 $Y-m-z r$，新噪声还抵掉排序中的 $I$。余下正是同一个 $C$ 下在 $z g$ 取 $j$ 阶自由导数，因为 $Cg=r$。取 $z$ 的 $k$ 次导数得到 (7)。令 $B$ 取右侧张量的共轭单位方向，由 (4)、(6) 与 Hölder，右侧二范数的 $p$ 阶均值开根至多
$$
                  C_{p,k}\eta^{k+a_k} C_p^{j+1}T^{j/2}\sqrt{j!}.
$$

再取 $k=0$，只须估计 $j\ge1$ 的 $T_j(\mathcal D)$。令 $B$ 为它的共轭单位方向，有
$$
           \|T_j(\mathcal D)\|_{\rm HS}=\mathbb E_P[J_B\mid\mathcal D],
                       \qquad \mathbb E_{P_*}[J_B\mid\mathcal D]=0 .
$$
记 $D_0$ 为旧记录的似然比，$D$ 为新旧联合记录的似然比。与 (5) 相同，有某个 $a>0$ 使 $|D-1|>\eta^a$ 及 $D_0<1/2$ 在 $P,P_*$ 下的概率均至多 $e^{-\eta^{-a}}$。在 $D_0\ge1/2$ 上，右侧第一式可用
$$
          2\mathbb E_{P_*}[|D-1|\,|J_B|\mid\mathcal D]
$$
上控。其 $L^p(P)$ 界可这样取得。在 $1/2\le D_0\le2$ 上先换到 $P_*$，仅付固定常数。在 $|D-1|\le\eta^a$ 的部分按参考条件矩计算。余下部分将 $|D-1|$ 换成 $1+D$，第二项改为 $D_0$ 乘真实条件均值，分别按参考与真实律作 Jensen 及 $2p$ 次 Hölder，按小概率和 (6) 合并。$D_0$ 不在该区间时直接在真实律用 (6) 及小概率。故
$$
     \left\|\,\|T_j(\mathcal D)\|_{\rm HS}\,\right\|_{L^p(P)}
                           \lesssim_p\eta^a C_p^{j+1}T^{j/2}\sqrt{j!}.
$$
用 $l_F^{(k)}(0)=O_k(\eta^k)$ 补回 (7) 所减的项。在 (2) 取充分小的 $d_p$，按几何级数求和，证明 (2)。形式对数和极化只需同一结论在若干固定更高阶的均值，故也有 (3)。

## 固定完整报告

若 $\Lambda$ 确定且绝对行和至多 $C T$，例如 $\Lambda=T I$，给定后验窗 $|g_i|\le C_1 v_i$，可直接在 (2)–(3) 取
$$
                  F=(I+\Lambda A)^{-1}g .
$$
确实逆的算子范数至多 $1+T$，由
$(I+\Lambda A)^{-1}=I-\Lambda^{1/2}(I+\Lambda^{1/2}A\Lambda^{1/2})^{-1}\Lambda^{1/2} A$
得到。按[逐点范数的逆式](report.md#操作空间)，再付 $C(1+T)^2$ 就可控制逐点范数。故将 $F$ 除以 $C(1+T)^3$ 使用定理，再按 $k$ 次齐次性恢复，对数代价可以吸收到新的额外正幂。这里若 $\Lambda$ 由记录选择，则上述 $F$ 一般不再确定，本段不适用。
