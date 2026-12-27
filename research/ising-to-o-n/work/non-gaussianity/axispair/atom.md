# 由一枚磁根承担的响应和接近负一的纵横比

**研究推导，待复核。** 同[普通桥的磁行](density.md)的有限图和实轴单位，非负窗 $f$，$V(f,f)>0$。写 $P_i=f_i V(i,f)$，零质量点略去。令 $m_i(t)=\langle X_i\rangle_{tX_f}$，对 $t>0$ 用[实场的单腿正留数](../../../../phase-diagram/work/fieldpower/pole.md#窗的比较)写
$$
       \frac{m_i(t)}{t V(i,f)}
             =\int q_r(t)\,d\nu_i(r),\qquad
      q_r(t)=(1+t^2r/2)^{-1}.
$$
$\nu_i$ 是概率，正半轴上的原子只在 $Z_f$ 的倒根处。记按重数递减的前两枚为 $\lambda,\mu$，不足补零。纵向和横向连通二点分别为 $m_i'(t)$、$m_i(t)/t$，置
$$
    \alpha_i(t)=\frac12\left(1+\frac{t m_i'(t)}{m_i(t)}\right)
               =\frac{\int q_r(t)^2\,d\nu_i(r)}
                      {\int q_r(t)\,d\nu_i(r)} .
$$

## 结论

对任一简单正倒根 $r$，当 $0<\epsilon\le c$ 时有
$$
       \boxed{\qquad
           \sum_{\nu_i\{r\}\ge1-\epsilon}P_i
                             \le C r\epsilon^2 .
          \qquad}                                                  \tag{1}
$$
常数绝对，不随该根离其它根的距离变化。特别可以对所有简单根求并，右端改为 $C V(f,f)\epsilon^2$。

令 $E_t=\{i:\alpha_i(t)\le\epsilon\}$，$M(t)=\sum_i f_i m_i(t)$。则对任意 $t>0$ 有
$$
       \boxed{\qquad
          \frac{\sum_{i\in E_t} f_i m_i(t)}{M(t)}
                              \le 2\sqrt{\epsilon}.
          \qquad}                                                  \tag{2}
$$
若 $q_\mu(t)\ge2\epsilon$，则进一步有
$$
 \boxed{\quad
   \frac{\sum_{i\in E_t}P_i}{\lambda}
      +\frac{\sum_{i\in E_t} f_i m_i(t)}{M(t)}
                    \le C\epsilon^2 q_\lambda(t)^2/q_\mu(t)^4 .
       \quad}                                                       \tag{3}
$$
例如 $t^2\mu$ 有界时右端可取 $C'\epsilon^4$，因为非空时必有 $q_\lambda(t)\le\epsilon$。这两个平均都保留了 $f_i$，没有给支撑外的单个活动点同样的比较。

## 换用实际谱带上的剂量

设 $0\le h\le f$，$A=V(h,f)>0$。$\nu_h$ 是各 $\nu_i$ 按 $h_i V(i,f)/A$ 加权的平均。令 $J_h=\langle z_h^2\bar z_f^2\rangle/(2A^2)$。若 $\nu_h\{r\}\ge1-\epsilon$，则 $J_h\le2\epsilon$，由[一侧根表的证明](reverse.md#单个极点上的留数)直接将首本征向量换成 $r$ 所在的单位本征向量即可。要用 $r$ 代替最大根，还须在[共线矩阵式](ghost.md#两端共线时的一阶项)中改用实场两点。

令 $s$ 乘 $h$、$t$ 乘 $f$，$u(s)=\langle X_f\rangle_{s X_h}/(sA)$，$v(t)=\int q_\rho(t)\,d\nu_h(\rho)$。只要
$$
           1-u(s)+1-v(t)+stA\le c_1
$$
且绝对常数 $c_1$ 足够小，就有 $J_h\gtrsim (stA)^2$。确实在所引矩阵 $R_s=(I+\mathrm i s E)^{-1}$、$S_{\pm t}=(I\pm\mathrm i t D)^{-1}$、$J$ 中，取一次迹并在两边分别作一次微分，得
$$
 \begin{aligned}
       \|(I-R_s)J\|_{\rm HS}^2 &\to A(1-u(s)),\\
       \|J(I-S_{\pm t})\|_{\rm HS}^2 &\to A(1-v(t)).
 \end{aligned}
$$
这是因为 $(I-R_s)^*(I-R_s)=I-\operatorname{Re}R_s$，而 $\operatorname{Re}\operatorname{tr}(R_s JJ^\top)\to A u(s)$；另一边同理。因此 $\operatorname{tr}(R_s J S_{\pm t}J^\top)$ 与 $A$ 只差 $O(\sqrt{c_1}A)+o(1)$。二次起的行列式余项仍至多 $O((stA)^2)$。原来的正反两角之差和[圆周系数 (3)](ghost.md#两次实场各保留同号标签)便给所说结论。

从 $s=c_2/\sqrt{V(h,h)}$、$t=c_2/\sqrt r$ 开始，必要时减小 $s$ 使 $stA\le c_2$，$c_2$ 为充分小的绝对正数。则 $1-u(s)\le s^2 d_{f|h}/2\le c_2^2/2$，$1-v(t)\le\epsilon+c_2^2/2$。所以
$$
                J_h\gtrsim \min\{1,A^2/(r V(h,h))\}.
$$
用[子窗放回 (3)](density.md#将一个子窗放回终窗)的 $V(h,h)\lesssim A J_h$，得到 $A\lesssim r\epsilon^2$。取 $h=f\mathbf1_{\{\nu_i\{r\}\ge1-\epsilon\}}$ 即为 (1)。

## 纵横比

对 $S\ge1$，以 $q_r(t)\,d\nu_i(r)$ 归一后用 Jensen，
$$
      \frac{m_i(t/S)}{m_i(t)}
          =S\,\frac{\int q_r(t)[1+(S^2-1)q_r(t)]^{-1}d\nu_i(r)}
                     {\int q_r(t)d\nu_i(r)}
          \ge\frac{S}{1+(S^2-1)\alpha_i(t)}.
$$
在 $E_t$ 上取 $S=1/\sqrt\epsilon$，再用 $M(t/S)\le M(t)$，由全窗磁化导数为方差即得 (2)。

若 $q_\mu(t)\ge2\epsilon$ 且 $E_t$ 非空，则 $\lambda$ 简单。对每个 $i\in E_t$，由 $\int q_r(q_r-\epsilon)d\nu_i\le0$ 分开首根和后面所有根，得到
$$
     (1-\nu_i\{\lambda\})q_\mu^2/2\le\epsilon q_\lambda,
             \qquad \int q_r\,d\nu_i\le 2q_\lambda .
$$
此处各 $q$ 的参数均为 $t$。首项给出 (1) 需要的阈值。若该阈值超过 (1) 所许的常数，则仍有 $\nu_i\{\lambda\}\ge1/2$，由
$(1-\nu_i\{\lambda\})q_\mu^2/2\le\nu_i\{\lambda\}\epsilon q_\lambda$
可见。故 $\sum_{E_t}P_i\le2\lambda$，因为 $f$ 自身的对数微分给 $\sum_i P_i\nu_i\{\lambda\}=\lambda$。这证明了 (3) 第一项。再用 $M(t)\ge t\lambda q_\lambda$ 及积分的上界，得到第二项。
