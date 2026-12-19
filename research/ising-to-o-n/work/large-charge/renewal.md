# 由首次抵达后的终点分布控制正场横向质量

取[正场吸收过程](absorption.md)相同的记号。三维自由极限，$0<h\le1$，$\beta>0$ 固定，齐次纵场沿 $X$。记
$$
 H(t)=\frac hM\sum_{x_1\ge t}K_h(x),\qquad
 v_r=m_0\big(h\mathbf1_{\{x_1\ge r\}}\big),\qquad r\ge1 .
$$
$v_r$ 是只向前方半空间加场时的原点磁化，不带其他外场。有限自由盒中的值随体积不减，极限存在。用 $W_j$ 表示 $Q_j=[-j,j]^3$ 外全锁到 $X$ 正方向时的中心磁化，$W_0$ 也按这个定义。于是 $v_r\le\min(M,W_{r-1})$。

## 终点尾与中间层

有仅依赖 $\beta$ 的 $c>0$，对所有整数 $t\ge0,r\ge1$ 成立
$$
 \boxed{\displaystyle
 H(t+r)\le\frac{v_r}{c h}[H(t)-H(t+1)],
 \qquad
 m_T(h)\ge \sup_{r\ge1}\frac1{2r}
       \log\left(1+\frac{c h r}{v_r}\right).}                         \tag{1}
$$
这给出整个正半空间磁化函数对长距离尾的控制，可以按每个场强选取半径。

先在有限自由盒从原点运行吸收过程。若终点的第一坐标至少为 $t+r$，开路在停下前必首次抵达第 $t$ 层。记首达点为 $i$，此时的削弱记录为 $p$。最近邻性保证 $p_i=1$，且整个 $x_1\ge t$ 的区域均未受削弱。条件于首达状态，此后终点位于 $x_1\ge t+r$ 的概率等于
$$
 \frac{h}{m_p(i)}\sum_{x_1\ge t+r}p_x K_p(i,x)
 \le\frac{m_{p,\mathrm{far}}(i)}{m_p(i)}
 \le\frac{v_r}{m_p(i)} .                                                \tag{2}
$$
第一步用横向核随场下降，把其他点的外场去掉再用 Ward，$m_{p,\mathrm{far}}$ 为只保留远半空间场的磁化。第二步用磁化随耦合和场不减，恢复完整图。另一方面立即停在 $i$ 的概率为
$$
 \frac{h}{2m_p(i)}\int_0^1\frac{Z_{p^{i,u}}}{Z_p}\,du
 \ge\frac{c h}{m_p(i)},\qquad c=\tfrac12 e^{-6\beta-1}.
$$
取比值即消去首达点的未知磁化。积分首达记录，立即停下仅占终点在第 $t$ 层事件的一部分，得到第一式的有限盒版。使用[步数的指数矩](absorption.md)在固定 $h$ 下送盒至全格，得所写不等式。

将第一式在从 $t$ 起的 $r$ 个相邻层相加，利用 $H$ 不增，得
$$
 H(t+2r)\le (1+ c h r/v_r)^{-1} H(t).
$$
对 $t$ 迭代，另一侧用反射对称，尾和求和即得质量下界。若想保留常数，可对任意整数 $l\ge1$ 求 $l$ 层之和，得到 $m_T(h)\ge (l+r)^{-1}\log(1+c h l/v_r)$。

## 自由半空间的加强

取有限非空集合 $D\subset\{0\le x_1<a\}$，$a\ge1$ 为整数。以 $G^+(0,y)$ 表示**自由半空间** $\{x_1\ge0\}$ 的零场点积，原点在边界。设
$$
 B_D=\tfrac12\sum_{y\in D}\big(G^+(0,y)-M^2\big)_+ .
$$
则对每个 $r\ge1$，
$$
 H(t+r)\le\frac{v_r}{h B_D}\,[H(t)-H(t+a)],\qquad
 m_T(h)\ge\frac1{r+l+a}\log\left(1+\frac{h B_D l}{a v_r}\right)
 \quad(l\ge1) .                                                        \tag{3}
$$
当 $B_D=0$ 时只取平凡的质量下界零。

证明取首达后的状态，在 $i+D$ 中直接读取终点。由[首击检测 (4)](../lee/phase/stop.md)，
$$
 2K_p(i,i+y)\ge G^+_{\Lambda,i}(0,y)-m_p(i)m_p(i+y)
 \ge G^+_{\Lambda,i}(0,y)-M^2,
$$
这里 $G^+_{\Lambda,i}$ 为以 $i$ 为起点的未削弱前方半空间和有限盒的交内零场自由点积。第一步由总点积随外场不减、纵向协方差不超过横向核及零场增边比较。因 $p_{i+y}=1$，同 (2) 比较后可将立即停止改为停在 $i+D$，将 $c$ 改为相应的有限和。为避免首达点贴近盒壁，先仅计 $|i|_\infty\le A$ 的首达记录。其余记录总概率按步数尾至多 $(1+h/(6\beta M))^{-A}$。固定 $A$，增大盒子，此有限组起点上的检测和一致趋于 $B_D$。再送 $A\to\infty$ 得 (3) 第一式。在 $l$ 个相邻层相加，右侧各个终点至多被计 $a$ 次，故
$$
 h B_D l H(t+l+a+r)\le a v_r[H(t)-H(t+l+a+r)].
$$
迭代即可。该式保留自由面损失，没有把半空间裸点积替换成更大的全格点积。

## 条件下的幂次改进

如有 $W_s\le C(1+s)^{-\alpha}$，$\alpha>0$，取 $r=\lceil h^{-1/(1+\alpha)}\rceil$，(1) 给
$$
 m_T(h)\gtrsim h^{1/(1+\alpha)} .
$$
例如 $\alpha=1/2$ 会给 $h^{2/3}$。在 $\beta_\chi$ 不需要假设该幂次也有无条件版本。由[柱体的一臂压强比较](../os/vector/twist.md) $W_{5s}^2\lesssim\mathcal T_s X_{2s}/s^3$，代 $r=5s+1$ 得
$$
 m_T(h)\ge \sup_{s\ge1}\frac{c}{s}
       \log\left(1+\frac{c h s^{5/2}}{\sqrt{\mathcal T_s X_{2s}}}\right).
$$
此处 $X_s$ 为全格自由零场点积在 $Q_s$ 上之和。临界红外界 $X_{2s}\lesssim s^2$ 只把对数中的分数从下方控制为 $c h s^{3/2}/\sqrt{\mathcal T_s}$。缺少更强的终点检测或磁化衰减估计，不能用所求的 $\mathcal T_s$ 上界作无条件输入。
