# 任意普通桥的末图磁行与三次弱型

**研究推导，待复核。** 任意有限零场球面铁磁图，固定整数 $N\ge2$，逐点半径可不同。按[两端三加一亏损](ghost.md)的单位，取非负窗 $f,y$，$V(y,f)>0$。$\lambda$ 为 $f$ 的第一倒根。先在这张图上读完一条普通 $y\to f$ 桥，以其质量归一，末图记星号。定义两份磁行
$$
        P_i=f_i V(i,f),\qquad
        B_i=f_i\mathbb E_{yf} V_*(i,f),\qquad
                      b_i=B_i/P_i .
$$
在 $P_i=0$ 处令 $b_i=1$。两份行均未归一为概率。它们和实际 $y\to f$ 的终点律不同。

## 结论

有 $0\le B\le P$。存在绝对常数 $c,C>0$，使
$$
  \boxed{\qquad
      \sum_{b_i\le\epsilon} P_i\le C\lambda\epsilon^2,\qquad
      \sum_{b_i\le\epsilon} B_i\le C\lambda\epsilon^3
                      \quad(0<\epsilon\le c).
         \qquad}                                                    \tag{1}
$$
所以 $P$ 对 $B$ 绝对连续，密度满足三次弱型界。对 $1\le p<3$ 还有
$$
   \boxed{\quad
       \sum_{P_i>0}B_i\big[(P_i/B_i)^p-1\big]
                       \le C\,\frac{\lambda}{3-p} .
        \quad}                                                       \tag{2}
$$
无需 W，起端可任意弱。由于对每张图逐次成立，两式可在任意真实前缀停法以后以当前图为准使用。

## 将一个子窗放回终窗

令 $0\le h\le f$，$A=V(h,f)>0$，按[双臂损失](../spur/barrier.md#有限图的不等式)写
$$
       J(h,k)=
      \frac{\langle z_h z_k\bar z_f^2\rangle}{2V(h,f)V(k,f)},\qquad
               J_h=J(h,h).
$$
两份配对等权和普通桥拼接给 $b_i=J(y,i)$ 于 $P_i>0$，故 $0\le b_i\le1$。由同号两腿的正半定型，
$$
           1-J(y,h)\le\sqrt{(1-J(y,y))(1-J_h)} .
$$
特别 $J_h\le2 J(y,h)$。关键的子窗估计为
$$
       \boxed{\qquad
        V(h,h)\lesssim A J_h,\qquad
              J_h\le c_0\quad\Longrightarrow\quad
                 A\lesssim d_{h|f}\,J_h^2 .
              \qquad}                                               \tag{3}
$$
两项都不再含 $y$。确实，把两枚负窗之一从 $f$ 缩到 $h$，逐项非负给
$$
       2A^2 J_h
        \ge \langle z_h^2\bar z_h\bar z_f\rangle
          = 2A\{V(h,h)-d_{f|h}\}.
$$
最后一式由两轴共同转动。$d_{f|h}$ 至多是 $h$ 的最大倒根，故
$$
        d_{f|h}\le\sqrt{V(h,h)^2-\langle X_h^4\rangle/3}
                      \le\sqrt{2/3}\,V(h,h)
$$
由[单腿正留数](../../../../phase-diagram/work/fieldpower/pole.md#窗的比较)及四阶矩的下界得到。这证明 (3) 首式。再由[两份三加一亏损 (2)](ghost.md#结论)，
$$
       J_h\gtrsim\frac{A^2}{A^2+d_{h|f}d_{f|h}}
                  \gtrsim\frac{A}{A+C d_{h|f} J_h} .
$$
取 $c_0$ 充分小即得 (3) 次式。

取 $h=f\mathbf1_{\{b_i\le\epsilon\}}$。此时 $A=\sum_{b_i\le\epsilon}P_i$，$J(y,h)\le\epsilon$，$d_{h|f}\le\lambda$。故 (3) 给出 (1)。对 $b_i\le c$ 逐二进档求和给出 (2) 中的 $1/(3-p)$。在 $b_i>c$ 上每项至多为常数乘 $P_i-B_i$，全部差的和恰为 $d_{y|f}\le\lambda$，故得 (2)。

## 沿真前缀去掉小集合

沿用[自选子窗的前缀结论 (1)](prefix.md#结论)，起始图列上 $V_0(f,f)=1$，$1-\langle X_f^4\rangle_0/3\to0$，真实主桥的起窗任意弱。每个未结束的前缀 $\tau$ 取当前图，$y$ 取活动点，$B$ 是该前缀下对整桥末图的条件均值。令 $\alpha_\tau$ 为当前图第一倒根。对 $1\le p<3$，
$$
      \boxed{\qquad
       \sup_{\tau}\sum_{P_i>0} B_i
                      \big[(P_i/B_i-17)_+\big]^p
                 \xrightarrow{\Pr}0 .
         \qquad}                                                    \tag{4}
$$
事实上所引前缀结论在 $k=f$、$h=f\mathbf1_D$、$D$ 任意时给
$\sup_\tau\sum_i(P_i-17B_i)_+\to0$ 依概率。在 $b_i\ge\epsilon$ 上乘 $\epsilon^{1-p}$ 即可。其余项由 (1) 的二进档和至多为 $C_p\alpha_\tau\epsilon^{3-p}$。$\sup_\tau\alpha_\tau$ 依概率紧，故最后可送 $\epsilon\downarrow0$。此处保留了末图磁行，没有按绝对误差将分母替换为初图的磁行。
