# 远对集中与确定薄层场的响应必须同档出现

**研究推导，待复核。** 取[非负稀疏表](stripband.md)的三维 $N=3,4$、原温度偶周期极限、单份振幅逐面实验。$D/\tau\to0,\ \tau\to0$，$b=b_R,\ n=R^3,\ Y=n b^2,\ \rho=1+\eta,\ 0<\eta\le1/100$。这里把[确定薄层场](../cascade/plate.md)的比较直接用到段末任意选出的非负表。所得场强允许比原页大，但在**同一档**还有远对高值下界，且场强由系数的实际幅度决定。

## 结论

对 $t=l/R$ 用[时间块](stripprice.md#设置与判据) $B$，厚度 $l/2$，$l=1$ 时用厚度一。$S_B$ 是该层所有测量点的 $q$ 之和。对于零场原图 $\mu$，置
$$
  \mu_{h,B}(dq)=\frac{e^{hS_B}}{\mu(e^{hS_B})}\,\mu(dq),\qquad
   L_t(h)=\frac1n\sum_B\big(\mu_{h,B} S_B-\mu_{-h,B} S_B\big).
$$
在[段末振幅表 (2)](stripband.md#结论)给出的 $t,a$，写
$$
      u=a+1/2\in[1-3\eta,3/2+\eta],\qquad
          h=\frac{t^{-u-3\eta}}{n b}.
$$
则
$$
 \boxed{\begin{aligned}
   L_t(h)&\gtrsim_\eta \tau^{-1/4} b\,t^{-u+7\eta}
                  =\tau^{-1/4} hY\,t^{10\eta},\\
    \sum_{B,\pm}\log\mu\big(\exp(\pm2h S_B)\big)
                        &\gtrsim_\eta \tau^{-1/4} t^{-2u+4\eta}.
 \end{aligned}}                                                      \tag{1}
$$
常数不要求磁核与二荷平方根可比。同一 $t$ 上[同层远对的一次尾 (1)](stripmass.md#结论)成立，且其横向半径可取 $r\ge t^{u-1+13\eta}/2$。特别若远对只能在较小的切向距离出现，则 $u$ 必须相应增大。第二行来自第一行和凸性。

## 截去段末响应较大的行

在每个段末用两份振幅后验的无序对，取[同一档振幅读数](stripband.md#结论)的 $z,m=\mathbb E_{\rm 末}z,x,w$。$z\ge0$，$\mathcal E_t m^2\le C$，$\mathcal E_t w^2\le C_\eta$。若只留 $m\le t^{-6\eta}$ 的行，仍有
$$
          |\mathcal E_t(z w\mathbf1_{m\le t^{-6\eta}})|
                   \gtrsim_\eta\tau^{-1/4}t^{-1/2+2\eta}.             \tag{2}
$$
事实上删去处 $z$ 的一次积分至多 $C t^{6\eta}$。在 $z\le t^{-1-2\eta}$ 上乘上这一门槛，再按[大值截断](striprare.md#截掉小系数和大行)控制余尾，被删处 $z$ 的二阶范数至多 $C_\eta t^{-1/2+2\eta}$。用 Cauchy 即得。

## 只比较条件矩母函数的斜率

在终点后验 $\pi$ 上令
$$
    \Delta_j=\pi_{h,B} q_j-\pi_{-h,B}q_j,\qquad
                 \alpha=t^{1/2-3\eta}.
$$
下标仍表乘以同样的确定倾斜。对每行有
$$
        \alpha\frac{\max_j x_{ij}}{\sqrt{Y_t}}
        \le \frac{t^{1/2-3\eta-a-\eta}}{\sqrt{n_tY_t}}=h ,
           \qquad n_t=nt,\quad Y_t=Y t^{1-2\eta}.
$$
此处 $i$ 合并了两种行标号。用后验逐点正倾斜的格条件，$\pi$ 乘 $\exp(v w_i)$ 后的每点振幅均值在 $\pi_{\pm h,B}$ 的两数之间，$|v|\le\alpha$。积分得到
$$
            \log \pi(e^{\pm\alpha w_i})
                   \le \frac{\alpha}{\sqrt{Y_t}}\sum_j x_{ij}\Delta_j .
$$
在两份终点后验上以 $z_i/m_i$ 变测度，$m_i=0$ 的行忽略。熵不等式给
$$
      |\mathbb E_{\rm 末} z_i w_i|
         \le \frac{\mathbb E_{\rm 末}z_i\log(z_i/m_i)}{\alpha}
              +\frac{m_i}{\sqrt{Y_t}}\sum_j x_{ij}\Delta_j .
$$
第一项按所有行平均至多 $C_\eta t^{-1/2+3\eta}\log(2/t)$。确实 $\mathcal E_t z\lesssim1$，$\mathcal E_t z^2\lesssim t^{-1-2\eta}$，在 $z$ 加权下用 Jensen，另用 $-m\log m\le1$。

由非零单项的下界及列二次和上界，$\sum_i x_{ij}\le C_\eta\sqrt{n_t}\,t^a$。故在 (2) 所留行，第二项的平均至多
$$
       C_\eta\, b^{-1} t^{a-5\eta}\,
                  \frac1n \sum_{B}\sum_{j\in B}\mathbb E\Delta_j .
$$
[附加正负场的超鞅](../cascade/envelope.md#两份倾斜的后验均值)使最后一份平均至多 $L_t(h)$。代入 (2) 得 (1)。比较使用的是整份段末后验，$x$ 无须在各点启用以前已知，也无须把倾斜加入报告的速率。

## 层宽与幅度的关系

取 $\sigma=2/33$。由[齐次幂界](../skew/potential.md#结论)和[周期平板](../cascade/surface.md#周期地放置薄层)，$L_t(h)\lesssim(h l)^\sigma$。$hl$ 大时也可由振幅有界直接得出。结合 (1) 及 $b\gtrsim R^{-1-\eta}$ 得
$$
     \boxed{\qquad
       t^{(1-\sigma)u+\sigma-(7+3\sigma)\eta}
           \gtrsim_\eta \tau^{-1/4} R^{-1-\eta+\sigma(1-\eta)} .
                  \qquad}                                           \tag{3}
$$
例如给定任意小的 $\epsilon>0$ 再取充分小的 $\eta$，总有 $l\ge R^{2/33-\epsilon}$。在 $u\ge3/2-\eta$ 的档还须 $l\ge R^{35/97-\epsilon}$，此时极限指数为 $1-(1-\sigma)/(3/2-\sigma/2)$。尚未在更厚的档上排除 (1)。
