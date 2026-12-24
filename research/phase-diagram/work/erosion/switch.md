# 闭迹上翻一次方向所保留的有荷增量

研究推导，待复核。采用[根闭迹公式](../../../ising-to-o-n/work/xy-threshold/closed.md#闭迹测度)。下面固定整条闭游走和它留下的半径，只平均每一步附带的方向。证明在任一实际走过的键上，增场后普通键的响应受整组剩余荷的增量控制，损失一个对数。对多条键同时估计时，额外的对数只付一次。该结果还不足以排除假设温带。

## 有限图结论

取任意有限无自环图，耦合 $J_e\ge0$，同向场 $H\ge K\ge0$ 逐点比较。为避免混淆，这里的 $J_e,H_x,K_x$ **已经**乘上削弱后的半径。单份配分分别记为 $Z_H,Z_K$。对整数荷 $p$ 记
$$
 c_p=\langle e^{ip\cdot\theta}\rangle_H,\quad
 d_p=\langle e^{ip\cdot\theta}\rangle_K,\qquad D_p=c_p-d_p .
$$
图边 $e=uv$ 兼表示 $u-v$，取向任意。固定闭游走经过的边序列 $e_1,\ldots,e_n$，置
$$
     q=\tfrac12\sum_{i=1}^n\epsilon_i e_i,\qquad
     A=\overline{c_q^2},\quad B=\overline{c_qD_q},\quad b=B/A,
      \qquad \lambda=1-\overline{d_q^2}/A .
$$
上划线是各 $\epsilon_i=\pm1$ 独立等概率的平均。闭游走保证 $q$ 为整数，且至少一个选择给 $q=0$，从而 $A>0$。由 Ginibre，$0\le b\le\lambda\le2b\le2$，且 $\lambda<1$。

设 $S$ 是这条闭游走走过的若干**不同**的正耦合键，定义 $J(S)=\sum_{e\in S} J_e$。对每个 $s>0$ 有
$$
 \boxed{\quad
   \sum_{e\in S}J_e D_e
     \le b\left[
       J(S)+\frac{1+\sqrt2}{s}
           \left(\log\frac1b+s|S|+3(e^s-1)J(S)\right)
             \right].
 \quad}                                                              \tag{1}
$$
$b=0$ 时将右侧取零。特别在 $J_e\le C$ 时，取 $s=1$ 得
$$
       \sum_{e\in S}J_e D_e
              \le C'\lambda\left(|S|+\log(e/\lambda)\right).
                                                                        \tag{2}
$$
这里可先对 $b$ 用 $\log(e/b)$，再用 $x\log(e/x)$ 在 $[0,1]$ 递增。常数不依赖闭游走的长度、重访次数、盒子或两场强度。若只有单个 $e$，取 $s$ 与 $\log\log(e^e/b)$ 同阶还可节省一个迭代对数。

## 翻转一次

取[混合场 Gram 公式](../../../ising-to-o-n/work/xy-threshold/donor.md#保留供体差的-gram-矩阵)的实正弦向量 $U_p$。同奇偶的 $p,p'$ 满足
$$
  2\langle U_p,U_{p'}\rangle=
   c_{(p+p')/2}d_{(p-p')/2}-c_{(p-p')/2}d_{(p+p')/2},
       \qquad 2\|U_p\|^2=D_p .
$$
固定一个 $e$，将 $J_e$ 导数记 $\partial_e$，置 $\mathcal L_e=\partial_e+c_e+d_e$。在 Gram 公式中的两角 $\alpha,\alpha'$ 上各多乘同一余弦 $\cos(\nabla_e\alpha),\cos(\nabla_e\alpha')$，乘积正是两物理键余弦的半和。故
$$
   V=\tfrac12(U_{q+e}+U_{q-e}),\qquad
   4\|V\|^2=\mathcal L_e D_q .
$$
此处取由幂级数直接构造的向量，各荷共用相同的坐标。即使 $q$ 与 $q+e$ 奇偶不同，后一式仍只涉及 $q\pm e$ 的共同奇偶类。取 $q'=q+e$ 或 $q-e$，对 $\langle U_{q'},V\rangle$ 作 Cauchy，
$$
   \boxed{\quad
       (D_{q'}+c_e D_q-c_qD_e)^2
            \le 2 D_{q'}\mathcal L_e D_q .
   \quad}                                                            \tag{3}
$$
这一步保留了场增量中的两份供体。还可将 $c_e D_q-c_qD_e$ 等价地写为 $d_e D_q-d_qD_e$。

指定闭游走的一次 $e$ 步，取 $q'$ 为将这一步方向翻转后的荷。这是保留上划线权的对合。记
$$
    T=\overline{D_q(\partial_e+c_e)c_q},\qquad
    U=\overline{c_q\mathcal L_e D_q},\qquad
    W=\overline{c_q D_{q'}}=\overline{c_{q'}D_q}.
$$
因 $2(\partial_e+c_e)c_q=c_{q+e}+c_{q-e}$，有 $0\le W\le2T$。由 (3) 乘以 $c_q$ 再平均，用 Cauchy 后得
$$
 \begin{aligned}
 A D_e&\le c_e B+W+\sqrt{2WU}\\
      &\le c_e B+2T+2\sqrt{TU}\\
      &\le c_e B+(1+\sqrt2)(\partial_e+2c_e+d_e)B .                   \tag{4}
 \end{aligned}
$$
最后一步是二阶实对称矩阵的最大特征值界。注意这里的 $T$ 用到了未归一化的带荷配分，单独比较 $c_{q'}/c_q$ 会在小半径处失控。

## 在整条闭游走上控制重数

令 $\gamma_e$ 是边 $e$ 的走过次数。写
$$
        \widetilde A=Z_H^2 Z_K A,\qquad
        \widetilde B=Z_H^2 Z_K B .
$$
$\widetilde B$ 关于 $J$ 的幂级数系数均非负。事实上 $Z_H c_q$ 的 Fourier 展开非负，$Z_H Z_K D_q$ 的混合场展开是实正弦积分的平方和，最后再对方向求平均。下一步用的是 $0\le\widetilde B\le\widetilde A$ 在非负实耦合下的数值比较，无需比较两者的各个系数。

核心是一致界
$$
            J_e\partial_e\log\widetilde A\le 1+3J_e.                \tag{5}
$$
为证此式，先将 $Z_H^2 A$ 中方向求和。写两角为 $\delta+\alpha,\delta-\alpha$，插入恰成为
$$
                   \prod_e\cos^{\gamma_e}(\nabla_e\delta).
$$
在场键上增设鬼点，$\gamma$ 在这些边上为零。所有边都作双角 Taylor 展开，重数表 $m$ 对应的项为
$$
       \left(\prod_f\frac{(2J_f)^{m_f}}{m_f!}\right)
                     A_0(m) A_0(m+\gamma) ,
$$
这里鬼点键强取 $H_x$，$A_0(k)$ 为每支编号箭头独立等概率选向后全部平衡的概率。鬼点可自由共转。闭游走保证 $m$ 和 $m+\gamma$ 的每点度数奇偶一致。

给定其它边重数后，$m_e$ 的奇偶固定。可行取值上 $A_0(m)$ 和 $A_0(m+\gamma)$ 各自都在 $m_e$ 增加二时不增。事实上对任意全偶度表 $k$，记 $A_p(k)$ 为净流出量指定为 $p$ 的概率，加入两支箭头得到
$$
            A_0(k+2\mathbf e)=\tfrac12(A_0(k)+A_{2e}(k))\le A_0(k).
$$
末个比较只需在 $u,v$ 外的每点将出入箭头作均匀双射。各外点的配对数只由度数决定。先固定无向配对，得到一些闭圈、同端的链和 $a$ 条两端不同的链。前两类方向数相同，最后一类的计数分别为 $\binom a{a/2}$ 和 $\binom a{a/2-1}$，$a$ 必偶。这证明所需比较。

于是给定其余的 $m_e$ 分布受均值 $2J_e$ 的 Poisson 变量限制在指定奇偶后的分布随机支配。两种条件均值为 $2J_e\tanh(2J_e)$ 和 $2J_e\coth(2J_e)$，均不超过 $1+2J_e$。再给 $Z_K$ 的普通导数至多加 $J_e$，即得 (5)。

## 一次性支付对数

将 $S$ 上耦合同时乘 $e^s$，用下标 $s$ 表示新量。由 (5) 积分，
$$
              \log(\widetilde A_s/\widetilde A)
                       \le s|S|+3(e^s-1)J(S).
$$
若 $B>0$，由 $\widetilde B$ 的非负展开，$\log\widetilde B_s$ 是 $s$ 的凸函数。因此
$$
  \frac{1}{B}\sum_{e\in S}J_e(\partial_e+2c_e+d_e)B
      \le s^{-1}\log\frac{\widetilde B_s}{\widetilde B}
      \le s^{-1}\left(\log(1/b)+s|S|+3(e^s-1)J(S)\right).
$$
代入 (4) 即得 (1)。若 $B=0$，非负幂级数给所有正 $J_e$ 的相应导数为零，由 (4) 直接得到结论。

## 在根闭迹中的位置

对[从小场到大场的损耗](../../../ising-to-o-n/work/xy-threshold/closed.md#两个场强之间的损耗)，记未削弱到已削弱的增压之差为 $D(r)$。记 $d\bar\nu_H,d\bar\nu_K$ 为方向已经求和的两份闭迹测度，这两个下标指在原图施加相应的场，计算 $A,B$ 时仍需乘半径。在同一条闭游走、同一份半径上有精确等式
$$
                \frac{d\bar\nu_K}{d\bar\nu_H}
                       = e^{2D(r)}(1-\lambda) .
$$
(1) 给出一个不需要原图作比较的 $\lambda$ 下界。其局限在于只直接触及走过的键，而且 $|S|$ 仍乘在 $\lambda$ 上。不能由这条下界认定 $\lambda$ 足以抵消整条轨迹的损耗。
