# 在每个已给出的子集上先中心化，再作熵收缩

**研究推导，待复核。** 用[真实二点的单点相对熵](single.md)。保留该页的任意有限零场图及局部上界。点权 $u_i\in[0,1]$，$U=\sum u_i$，$\rho(u)$ 总在原始未钉图上计算。对任意一批已钉点 $D$，记 $\lambda^D$ 为给出其具体自旋后剩余点的条件律。

## 逐份钉表的相对比较

写 $b(D)$ 为由 $D$ 到其余点的总边强加上外邻点个数。有
$$
 \boxed{\qquad
  \sum_{i\notin D}u_i D(\nu_i\Vert\lambda^D_i)
        \le C(1+b(D))\,\rho(u)\, D(\nu\Vert\lambda^D)
         \qquad\text{对任意 }\nu .
        \qquad}                                                     \tag{1}
$$
$D(\cdot\Vert\cdot)$ 表相对熵。这里的比较基准是同一钉值的真实条件律。若 $\nu=\lambda^D$，没有任何加性误差。

先单独取出 $D$ 的外邻位置。它们的总费用由普通数据处理不超过
$b(D)\max_i u_i\,D(\nu\Vert\lambda^D)$。对于余下各位置，本点热浴核和[未钉的平滑函数 $F_i$](single.md#只需邻点的一份奇读数比较)完全一致，只是该页的 $h_i$ 现在取为关于 $\lambda_i^D$ 中心化且二阶范数至多一。因 $\lambda_i^D/\sigma$ 一致上下有界，把 $h_i$ 减去 $\sigma h_i$ 后按该页 (4) 得到原图下的次高斯估计。

具体记 $Z=\sum_i c_i F_i$，$V_c=\sum_{ij}|c_i c_j|G_{ij}$，$c$ 支在非钉非邻点。$Z$ 不读 $D$。$\lambda^D$ 相对原图在未钉点的边缘密度至多 $e^{C b(D)}$，只用穿边。故当 $V_c>0$ 时，
$$
   \Pr_{\lambda^D}\{|Z-\mu Z|\ge x\}
       \le\min\{1,2\exp(C b(D)-c x^2/V_c)\}.
$$
由尾积分，$\|Z-\mu Z\|_{L^{2p}(\lambda^D)}
 \le C\sqrt{(b(D)+p)V_c}$。再减 $\lambda^D$ 下的均值，与独立副本之差比较并展开偶次矩，得
$$
          \log\lambda^D e^{t(Z-\lambda^D Z)}
                            \le C t^2 (1+b(D)) V_c .
$$
$V_c=0$ 时前式直接成立。用这一矩母函数估计把[单点平滑证明](single.md#先平滑每一个单点)中的参考律换成 $\lambda^D$。给出一色以外全部未钉点，剩余该色仍是乘积。密度归一时用 $\lambda_i^D$ 作单点参考，$\sigma$ 不再出现。故 (1) 成立。也可只读其余点的一部分，在 $\lambda^D$ 下作密度比延拓即可。

## 独立报告的熵

让 $A$ 的各点独立以概率 $u_i$ 选取，和自旋独立。报告 $A$ 及 $\omega_A$。有
$$
 \boxed{\qquad
     E_A D(\nu_A\Vert\mu_A)
          \le C(1+U)\rho(u)\, D(\nu\Vert\mu).
        \qquad}                                                     \tag{2}
$$
因 $\max_i u_i\le\rho(u)$，只须处理 $\max_i u_i\le1/2$。取 $A_t$ 各点以 $t u_i$ 独立选择，$0\le t\le1$，令
$W(t)=E D(\nu_{A_t}\Vert\mu_{A_t})$。按选择概率求导，并将第 $i$ 处加入前后的差用条件相对熵表示，
$$
 W'(t)= E_{A_t} E_{\nu_{A_t}}\sum_{i\notin A_t}
       \frac{u_i}{1-t u_i}
        D\big(\nu(\omega_i\in\cdot\mid \omega_{A_t})
                                   \Vert\lambda_i^{A_t}\big) .
$$
在每份 $A_t$、每个给定值上取 (1)，再给定 $A_t$ 积掉 $\omega_{A_t}$，右侧至多
$$
 C E_{A_t}\Big[
        (1+|A_t|)\big(D(\nu\Vert\mu)-D(\nu_{A_t}\Vert\mu_{A_t})\big)\Big]
               \le C(1+t U)D(\nu\Vert\mu).
$$
积分即得 (2)。这一路径全程比较相对概率，无须[多批方法](batch.md)中为撤掉加性一作密度分层。

## 三维原表

对三维最近邻 $m_*(\beta)=0$，原平移不变态或充分大偶周期，取任意 $n$ 个位置，等概率 $u_i=U/n$。由[点值二点 (3)](single.md#结论)，(2) 的收缩系数至多
$$
                            C(1+U)U n^{-1/3}.                       \tag{3}
$$
尤其 $U\le n^{1/6-\epsilon}$ 时有幂次收缩。相同系数可取于标签互信息及最大相关的平方，后者由输入密度取 $1+t f$ 并在零展开，先对中心化有界 $f$，再均方逼近。全格 (1) 的传递也可先在固定 $D$ 和观测范围内用条件密度连续收敛及熵对偶，再穷竭。

对任意非空报告集合的有限图设计，还可固定报告点数 $k$，在 $n$ 个位置中等概率不放回抽取。取 $\bar u_i=2k/n$，$2k\le n$，按独立设计后在抽到至少 $k$ 个点时均匀保留其中 $k$ 个。这一事件与自旋无关，概率有一致正下界，由二阶矩法即可。故 (3) 的 $U$ 换成 $k$ 后仍适用。
