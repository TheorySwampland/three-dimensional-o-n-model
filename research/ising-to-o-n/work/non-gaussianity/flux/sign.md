# 两份无色圈交叠中的有号部分

**研究推导，待复核。** 取[匹配核](pairing.md#匹配核的精确配方)的四分量模型及极限次序。延用[单表比较](../blocktilt/fair.md#有限图)的条件分色，在每一份圈表上把两访矩阵分为已知振幅的预测及误差。误差与另一份任意测试的配对可用逐圈独立正负号比较。预测则可对一整批非负测试做同样的比较。下文在交叠中只留下两份预测直接配对的一项。

## 两种分解

先在任意有限零场铁磁图上工作，$N=4$。使用[圈表](color.md#结论)的 $U,\sigma,K,A$。令 $K^\pm$ 分别只取 $\sigma_\gamma=\pm1$ 的圈，写
$$
      S=K^+-K^-,\qquad a_i=|z_i|^2,\qquad
      R=\mathbb E[K\mid a]-A,\qquad
      N_0=K-\mathbb E[K\mid a].
$$
这里按[条件 Poisson 表示](../insert/sample.md#真空圈的大小)联合实现 $a$ 及两层圈表，给出全图的 $a$，即使 $U$ 的行只取部分格点。具体说两层圈表在未规定各点总时间时独立，给出两层之和为一后，第一层的逐点总时间就是 $a$，第二层为 $1-a$。给出 $a$ 后两层重新独立，各自只规定自己的逐点总时间。按[两平面开口](../fock/pressure.md#给两枚不同的圈分平面)，$\mathbb E[K^+\mid a]$ 的每个矩阵元是第一块的条件角二荷二点乘一个确定正系数，故逐项递增。$\mathbb E[K^-\mid a]$ 则逐项递减，两者均值都是 $A/2$。

设 $L$ 从实矩阵空间线性映到任一有限维实 Hilbert 空间，范数记为 $|\cdot|$，$\Phi:[0,\infty)\to\mathbb R$ 为递增凸函数。则
$$
          \mathbb E\Phi(|LN_0|/2)\le \mathbb E\Phi(|LS|) .           \tag{1}
$$
若 $L$ 逐元非负，输出用欧氏坐标，且 $\Phi(u)=\psi(u^2)$、$\psi$ 递增凸，则另有
$$
          \mathbb E\Phi(|LR|/4)\le \mathbb E\Phi(|LS|) .             \tag{2}
$$
确实，给定 $a$ 另抽一份独立的 $(\widetilde K^+,\widetilde K^-)$。用条件 Jensen 将 $N_0$ 换成 $K-\widetilde K$。两层分别与其复制品作差，差独立且各自对称，可将第二份差改号，得到 $S-\widetilde S$，用凸性即得 (1)。

为证 (2)，记
$$
       F=L(\mathbb E[K^+\mid a]-A/2),\qquad
       G=-L(\mathbb E[K^-\mid a]-A/2).
$$
二者各坐标都递增且中心化。若 $H(x)=\Phi(|x_+|)$，其中正部逐坐标取，则每个偏导递增，因为 $\psi$ 递增凸。此处用单侧导数或先用光滑凸逼近即可。由[振幅正关联](../../os/vector/cluster.md#振幅单调差与正链权)，
$$
                       \mathbb E H(F)\le\mathbb E H(F+G).
$$
只需在 $F$ 处作一次支撑平面，偏导和 $G$ 的同坐标乘积的期望非负。对 $-F,-G$ 也成立，交换 $F,G$ 亦同。用 $F-G=LR$、$F+G=\mathbb E[LS\mid a]$，把 $F,G$ 各拆正负部，由三角、凸性及条件 Jensen 得 (2)。以下只用 $\Phi(u)=u^p,\ p\ge2$。

## 配成双中心项

给另一份独立圈表加撇号，$B$ 为任一确定实对称矩阵，$B_+$ 是对 $|B|$ 的逐元非负对称上界。令
$$
      W=\operatorname{tr}[(K-A)B(K'-A)B],\qquad
      W_0=\operatorname{tr}[R B R' B],\qquad
      Z_4=\sum_{\gamma,\eta}|(U^\top B_+ U')_{\gamma\eta}|^4 .
$$
则对任意 $2\le p<\infty$，
$$
      \boxed{\qquad
          \|W-W_0\|_p\le C p\,\|\sqrt{Z_4}\|_p .
       \qquad}                                                     \tag{3}
$$
对[匹配核](pairing.md#匹配核的精确配方)取 $B_+=I+t A(I-2t A)^{-1}$。此时在[四访界](color.md#结论)的纪录上，$\mathbb E Z_4\le C$。事实上展开为两份 $H$ 张量逐槽以 $B_+$ 收缩，只付 $\|H\|_{\rm HS}^2\|B_+\|_{\rm op}^4$。未在这里给出 $Z_4$ 的统一高阶增长率。

证明 (3)。两份 $N_0,N'_0$ 的项逐份条件化用 (1)，最多付四倍，余下
$$
      \operatorname{tr}(S B S' B)
               =\sum_{\gamma,\eta}\sigma_\gamma\sigma'_\eta
                                    (U^\top B U')_{\gamma\eta}^2 .
$$
在给定两份无色表后用两次 Khintchine 及 Minkowski，$p$ 阶代价至多 $C p\sqrt{Z_4}$。

对 $R,N_0'$ 项，先用 (1) 换成 $R,S'$，再在第二份无色表上对符号作 Khintchine。得 $C\sqrt p$ 乘
$$
      \left\|\left(\sum_\eta
              |\langle R,(BU'_\eta)(BU'_\eta)^\top\rangle|^2
                                    \right)^{1/2}\right\|_p .
$$
$U'_\eta$ 表第 $\eta$ 列。把各测试矩阵逐元拆成正负两部分，各自由 $(B_+U'_\eta)(B_+U'_\eta)^\top$ 逐元上控。对每一部分把全部 $\eta$ 同时放入 (2)，至多有限常数后换成 $S$。在给定第一份无色表后，对每个坐标再用一次 Khintchine，按 Minkowski 合计至多 $C\sqrt p\,\|\sqrt{Z_4}\|_p$。可先限有限多个 $\eta$，再由平方和的单调收敛放开。另一混合项相同。这个证明不能对 $W_0$ 重复最后一步，因为那时两个矩阵都含有按真实振幅所作的预测，没有独立符号。
