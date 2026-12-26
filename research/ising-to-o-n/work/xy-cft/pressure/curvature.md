# 同一真实样本的后验协方差必须超过逆精度

取[随机真角的单点预测](spectrum.md)所用 $D_0,D,R,T$、固定端柱和有界低能读数 $g$。$q=2\Delta\in(1,3/2)$，$M=|D|\asymp R^3$，$B=M a_R^2$。取全部 $D$ 内的原格单位自旋向量 $X$，读
$$
          Y_t=tX+W_t,\qquad t\ge0
$$
其中 $W$ 是独立标准 Brownian 运动。以下均用真实样本，研究推导待复核。

## 一个加权积分

记
$$
 \begin{aligned}
    m_t&=\mathbb E[X\mid Y_t],\qquad h_t=\mathbb E[g\mid Y_t],
              & C_t&=\operatorname{Cov}(X\mid Y_t),\\
    v_t&=\mathbb E[(X-m_t)(g-h_t)\mid Y_t],
              & H_t&=\mathbb E[(X-m_t)(X-m_t)^{\mathsf T}
                                      (g-h_t)\mid Y_t],\\
    A(t)&=\mathbb E|v_t|^2,\qquad
              & \ell(t)&=\frac{t\mathbb E[v_t^{\mathsf T}C_t v_t]}{A(t)}.
 \end{aligned}
$$
有固定 $\gamma>0$、$t_1<\infty$，使在任何无界曲率纪录上，$t_0=T^\gamma/B$ 满足
$$
 \boxed{\quad
   \int_{t_0}^{t_1}
    \mathbf1_{\{A(t)\ge R^{-2}\}}
       \left[\ell(t)-1-
             \frac{t\mathbb E\|H_t\|_{\rm HS}^2}{2 A(t)}\right]_+
             \frac{dt}{t}
      \ \ge\ \frac12\log(R^2 t_0)-C.
 \quad}                                                             \tag{1}
$$
括号在 $A(t)<R^{-2}$ 时按零计。右端是
$(q-1)(\log R)/2+\gamma(\log T)/2+o(\log R)$，有严格正的对数系数。特别对每个 $\kappa<1/2+1/(3-q)$，在区间内必有 $A(t)\ge R^{-2}$、$\ell(t)\ge\kappa$。此处 $\kappa$ 可以严格大于一。若只用确定向量 $b$，线性预测总有 $\mathbb E[b^{\mathsf T}C_t b]\le |b|^2/t$。该式没有含随机方向 $v_t$ 的结论。

## 固定精度端的二次误差

低精度端由[中段真实报告](white.md)及[两端得分的配对](spectrum.md#两个取样端)得到
$$
       \mathbb E|g-h_{t_0}|^2\ge c_0.
$$
这里 (1) 的每点预算在同时读两色时增大常数倍，缩小 $\gamma$ 即可。直接对线性报告用[同文的平滑 Fisher (3)](white.md#平滑确定读数的-fisher-界)，得到其对 $F+G$ 的预测二阶矩为 $o(T)$，无须二次角导数。

固定充分大的精度 $t_*$ 时有
$$
                       \mathbb E|g-h_{t_*}|^2\le C R^{-2}.           \tag{2}
$$
说明这一项时，用[活动切口](diffusion.md#二活动切口的精确能量)构造的 $g$。它是 $m\asymp R$ 道切口上
$$
       g_j(X)=\int_1^2\mathbb E_N f_{j,\alpha}
                         (L_{j,\alpha}X+N)\,d\alpha
$$
的平均。$L_{j,\alpha}$ 只用相邻两层，算子范数有固定上界，$f$ 为预测某个固定有界端读数的条件均值。缩小常数后有
$$
           \sum_j\int_1^2\mathbb E\|\nabla f_{j,\alpha}
                     (L_{j,\alpha} X+N)\|^2\,d\alpha\le C.
$$
记 $V=Y_{t_*}/t_*=X+t_*^{-1/2}N'$。取 $t_*$ 使各个 $I-t_*^{-1}L_{j,\alpha}L_{j,\alpha}^{\mathsf T}\succeq0$。用 $L_{j,\alpha}V$ 加上此协方差的独立高斯代替原输入，再积分这份补充噪声及 $\alpha$，得到仅由 $V$ 可算的 $\widehat g_j$。给定 $X$，$\widehat g_j$ 的均值是 $g_j$。它的条件方差由 Jensen 及标准高斯 Poincaré 控制，平均后至多为对应的梯度能量积分。分奇偶后同组层对互不相交，故各组给定 $X$ 的误差独立。两组相加并除以 $m^2$，得到 (2)。

## 精度变化和曲率

令 $Q(t)=\mathbb E h_t^2$。用[条件均值鞅](covariance.md#各给出对侧的整条路径)，创新 $d\widehat W_t=dY_t-m_t\,dt$，则
$$
            dh_t=v_t^{\mathsf T}d\widehat W_t,\qquad
            dv_t=H_t\,d\widehat W_t-C_t v_t\,dt .
$$
第二式由条件乘积减均值乘积的 Itô 公式得到。于是
$$
       Q'(t)=A(t),\qquad
       A'(t)=\mathbb E\|H_t\|_{\rm HS}^2
                            -2\mathbb E v_t^{\mathsf T}C_t v_t .
$$
由 (2) 在 $[t_*,2t_*]$ 选 $s$ 使 $A(s)\le C R^{-2}$，并取 $t_1=2t_*$。写 $L$ 为 (1) 左端。对 $\log\max(A,R^{-2})$ 从 $s$ 向回积分，得到 $t_0\le t\le s$ 时 $A(t)\le C R^{-2}t^{-2}e^{2L}$，而 $Q(s)-Q(t_0)\ge c_0/2$。积分即得 (1)。

还可直接读标准化报告 $Z=Y_t/\sqrt t$ 的密度 $p_t$，置
$$
     f_t(Z)=h_t,\qquad \mathscr L_t f
                        =\Delta f+\nabla\log p_t\cdot\nabla f .
$$
在 $A(t)>0$ 时有
$$
 \ell(t)-1-\frac{t\mathbb E\|H_t\|_{\rm HS}^2}{2 A(t)}
       =\frac{\tfrac12\mathbb E\|\nabla^2 f_t\|_{\rm HS}^2
                              -\mathbb E|\mathscr L_t f_t|^2}
                      {\mathbb E|\nabla f_t|^2}.                    \tag{3}
$$
事实上 $\nabla^2\log p_t=t C_t-I$，$\nabla f_t=\sqrt t\,v_t$，$\nabla^2 f_t=t H_t$。对概率密度两次分部积分得
$$
  \mathbb E|\mathscr L_t f_t|^2=
        \mathbb E\|\nabla^2 f_t\|_{\rm HS}^2
         -\mathbb E\left[(\nabla f_t)^{\mathsf T}
                                  (\nabla^2\log p_t)\nabla f_t\right],
$$
故得 (3)。用到的高斯混合在每张有限表上有界信号，分部积分可先截断。因而只要能在这些真实报告上将 (3) 的正部对数积分控制为 $o(\log R)$，就能排除大曲率。仅知 $p_t$ 有光滑的正密度并不能给这个上界。
