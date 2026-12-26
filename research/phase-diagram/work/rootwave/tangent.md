# 有序磁化球面附近的单荷过渡

研究推导，待复核。三维最近邻单位球面，固定 $N\ge3$ 和有序逆温度。沿用[正交化学势](pole.md#正交化学势)的记号，取一个电荷平面 $P$ 和单位向量 $n\perp P$。记
$$
      \lambda=m/\rho,\qquad B=\frac{N-1}{12\pi}\lambda^{3/2},
      \qquad
      I(x,b)=\sup_{\mu,H}\{\mu x+H\cdot b-\mathcal P(\mu,H)\}.
$$
$\mathcal P$ 是相对零场无偏移的[联合体增压](../../../ising-to-o-n/work/continuity/charge-direction.md#定理)。$I$ 是凸对偶。

## 结论

任取 $x,y\in\mathbb R$ 和 $w\in P$。则
$$
 \boxed{\quad
   \lim_{t\downarrow0} t^{-3/2}
         I\big(t x,(m+\sqrt t\,y)n+t^{1/4}w\big)
       =
       \sup_{\substack{z\ge0\\v^2\le\lambda z}}
          \left[xv+yz-B z^{3/2}
                       +\frac{|w|^2}{2m}\big(z-v^2/\lambda\big)\right].
       \quad}                                                       \tag{1}
$$
收敛在 $(x,y,w)$ 的紧集上一致。特别沿球面取
$b_t=\sqrt{m^2-\sqrt t |w|^2}\, n+t^{1/4}w$，得到
$$
       \lim_{t\downarrow0} t^{-3/2} I(t x,b_t)
         =\sup_{a\ge0}
                \left[|x|\sqrt\lambda\,a
                       -\frac{|w|^2}{2m}a^2-B a^3\right].
                                                                    \tag{2}
$$
这里平面内的投影与 $t^{1/4}$ 同阶。当 $w=0$ 时右边为 $4\sqrt\pi |x|^{3/2}/(3\sqrt{N-1})$。固定非零 $x$，当 $|w|\to\infty$ 时右边等价于 $m^2 x^2/(2\rho |w|^2)$。与[固定方向的二次式](../../../ising-to-o-n/work/continuity/magnetization-cost.md#结论)在同一尺度吻合。未将两次极限换序。

## 小于真实质量时的横向场

令 $X$ 是 $P$ 内一根单位轴，$p(h)$ 是常规实场增压，记
$$
 Q(\mu,h,s)=\mathcal P(\mu,h n+s X)-p(h),\qquad
 C_h(\mu)=\sum_x e^{\mu x_1}T_h(x).
$$
当 $h>0,\ |\mu|<\tau_h$ 时，
$$
      Q(\mu,h,0)=0,\qquad
         0\le \frac{Q(\mu,h,s)}{s^2}
                  \le \frac12 C_h(\mu),
        \quad
         s\mapsto\frac{Q(\mu,h,s)}{s^2}
                     \ \text{在 }s>0\text{ 上不增}.                  \tag{3}
$$
前两项由[正交场公式 (1)、(2)](../../../ising-to-o-n/work/continuity/charge-mass.md#定理)及最后的单调性得到。为见单调性，用该文[有限层数两荷源 (9)](../../../ising-to-o-n/work/continuity/charge-mass.md#三固定层数的双荷源)的真空矩阵元 $D_{L,k}(s)$。固定周期横截面和时间长度 $k$ 时，其对数为 $\sum_j\log(1+\lambda_j s^2)$，$\lambda_j>0$，所以商不增。先送 $k\to\infty$ 再送截面趋于无穷，除以体积的对数在每个固定 $s>0$ 处趋于 $Q$。这里用正场使矩阵元读到首值，不需多荷源共同的稳定逼近。

若 $h\to0,\ \mu/\sqrt h\to u,\ |u|<\sqrt\lambda$，则由[真实质量与平面谱 (2)](pole.md#结论)，
$$
          h C_h(\mu)\longrightarrow\frac{m}{1-u^2/\lambda}.
$$
事实上在 $b$ 的单份平面谱上，偏移和与无偏移和之比为
$[1-\sinh^2(\mu/2)/\sinh^2(b/2)]^{-1}$。支撑上 $b\ge\tau_h$ 使之有界，归一谱中 $U(b)\to1/\lambda$ 依概率成立，且 $h\chi=M(h)\to m$。

对任一 $s>0,\ s/h\to0$ 的列，还有
$$
           \frac{h Q(\mu,h,s)}{s^2}
                         \longrightarrow\frac{m}{2(1-u^2/\lambda)}.
                                                                    \tag{4}
$$
上界已证。下界由 (3) 将 $s$ 换为固定 $\delta h$，再用[联合方向选择 (1)](../../../ising-to-o-n/work/continuity/charge-direction.md#定理)。这给下极限至少为
$$
     \delta^{-2}\max_{0\le a\le1}
          \left[m(\sqrt{1-a^2}-1)+m\delta a+\rho u^2 a^2/2\right].
$$
先取 $a=\delta/(1-u^2/\lambda)$，再送 $\delta\downarrow0$ 即可。这里避免了将每个固定 $h$ 的横向四次余项用于变化的背景场。

## 对偶中的尺度

由平面内及其正交补的转动对称，取 $H=h n+sX$，$h,s\ge0$，$X$ 沿 $w$，$\mu\ge0$，$x$ 换为 $|x|$。写 $d=\sqrt{h^2+s^2}$。只须考虑对偶表达式非负的参数。由联合凸性及反射，$\mathcal P(\mu,H)\ge\max(p(d),g(\mu))$。又 $g(\mu)\ge\rho\mu^2/2$，$p(d)-m d>0$ 在 $d>0$ 成立，离开零后至少线性增长，由[实场压强 (2)](../thermal/correction.md#结论)及凸性即可。因此
$$
      \mu\lesssim t+\sqrt d,\qquad
      p(d)-m d+m(d-h)
          \lesssim t(t+\sqrt d)+\sqrt t\,d+t^{1/4}s .
$$
所有常数允许 $(x,y,w)$ 在紧集内变化。因 $d-h\ge s^2/(2d)$，末项可由 $m(d-h)/2+C\sqrt t\,d$ 吸收。于是 $d\to0$。代入 $p(d)-m d\gtrsim d^{3/2}$ 得
$$
                    d=O(t),\quad \mu=O(\sqrt t),\quad
                                      s=O(t^{5/4}).
$$
$d=0$ 时直接可读。若 $h=o(t)$，则 $d=o(t)$，$\mu=o(\sqrt t)$，$s=o(t^{5/4})$，故除以 $t^{3/2}$ 后的对偶值上极限至多为零。

## 读出内部和边缘

设 $h/t\to z>0,\ \mu/\sqrt t\to v\ge0,\ s/t^{5/4}\to a\ge0$。由[联合方向选择 (3)](../../../ising-to-o-n/work/continuity/charge-direction.md#定理)及对偶表达式非负，必有 $v^2\le\lambda z$。在严格不等时，由 (4) 及 $p(h)=m h+B h^{3/2}+o(h^{3/2})$，对偶表达式除以 $t^{3/2}$ 的极限为
$$
        |x|v+yz-Bz^{3/2}
                    +|w|a-\frac{m a^2}{2(z-v^2/\lambda)} .
$$
当 $a=0$ 直接用 (3)。在 $v^2=\lambda z$ 时，利用增压关于 $|\mu|$ 不减，可先把 $v$ 减到任一固定 $v'<v$，只对增压项使用 (4)。送 $v'\uparrow v$，若 $a>0$ 就与非负矛盾，若 $a=0$ 则对偶值的上极限至多为 $|x|v+yz-Bz^{3/2}$。

内部对 $a$ 取最大即得 (1) 的上界。下界在任何固定内部参数用相同尺度作对偶测试，再以连续性趋近边缘即可，包括 $z=v=0$。同一证明允许 $(x,y,w)$ 趋向给定点，右侧因 $B>0$ 可局部限制到有界闭集，故收敛在紧集一致。球面上 $y\to-|w|^2/(2m)$，优化时对固定 $v$ 取 $z=v^2/\lambda$ 即得 (2)。
