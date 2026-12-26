# 大正质量下热磁响应的空间密度

**研究定理，推导待复核。** 原 GG 齐次真空，$T$ 为共同加法中心的热场，$Y=J/c_e$。取 $0<a<b<\infty$，$s\in[a,b]$，质量 $t=s/r^2$，$\mathbb E_t$ 取任一侧真空。对实 $h\in L^2(\mathbb R^3;\mathbb R^3)$，记
$$
   \mathcal A_{r,s}(u;h,h)
       =-\frac{\operatorname{Cov}_t(T(u),Y(h)^2)}{2 e^3 r^3},
       \qquad
   D(s)=\frac1{48\pi s^{3/2}} .
$$
对非负有界紧支可测 $u$，这是非负数。按[热导数的正测度](../gauge/thermal.md#导数作为正测度)及[局部热测试 (1)](../guard/thermal.md#结论)，它在空间上有非负密度，以极化定义两个不同的磁槽。下文用 $\mathcal A_{r,s}(dx;h,h)$ 表相应测度。

## 结论

在 $[a,b]\times\mathbb R^3$ 上有总变差收敛
$$
   \boxed{\quad
        \mathcal A_{r,s}(dx;h,h)\,ds
             \ \longrightarrow\
         D(s)\,|P_T h(x)|^2\,dx\,ds ,\qquad r\downarrow0 .
    \quad}                                                         \tag{1}
$$
对 $h$ 在任意 $L^2$ 紧集上一致，任意两枚磁窗可极化。因此允许用随 $r$ 变动的共同有界可测热窗读取 (1)。质量参数在一个相对尺度上积分，无须假设全空间热导数等式，也未给逐质量的同式。

证明以一族局部旋度窗逼近外部任意固定磁窗。这是在热响应的半正定二次型下逼近，计算所需的低频交叉项见[一枚流在物理长度的极限](crossrate.md#结论)。

## 总质量上界

由[区间热响应 (2)–(3)](../current/response.md#结论)，
$$
       \int_a^b \mathcal A_{r,s}(1;h,h)\,ds
          \le\frac{\mathbb E_{(b/r^2)-}Y(h)^2-
                         \mathbb E_{(a/r^2)+}Y(h)^2}{e^2 r}
           \longrightarrow \int_a^b D(s)\,ds\,\|P_T h\|_2^2 .
                                                                    \tag{2}
$$
最后用[大正质量的全频率二点式 (2)](residue.md#结论)及 Plancherel。左侧上界对充分小的 $r$ 为 $C_{a,b}\|P_T h\|_2^2$。故用热响应的 Cauchy 不等式，(1) 只须对 $z=P_T h$ 光滑且平方可积的情形证明，最后逼近并用有限网即得紧集一致性。以下可取 $z$ 为横向 Schwartz 窗。

## 一枚局部试探窗

用[混合响应](crossrate.md)的 $\phi,\beta_v,U_{r,x},K_{r,x}$。先固定径向截尾 $\chi$，令
$$
     \phi_{r,x}(y)=\phi((y-x)/r),\qquad
     w_{r,x,v}(y)=r^{-3/2}(\operatorname{curl}\beta_v)((y-x)/r).
$$
由[源变换 (2)](../gauge/joint.md#两份联合律)和 $R(w_{r,x,v})=e\sqrt r K_{r,x}(\beta_v)$ 得
$$
 \begin{aligned}
  r^{-3/2}\mathcal A_{r,s}(\phi_{r,x};w_{r,x,v},h)
                        &=v\cdot B_{r,s}(h)(x),\\
     \mathcal A_{r,s}(\phi_{r,x};w_{r,x,v},w_{r,x,v})
                        &=d_{r,s}(\chi)|v|^2,\\
     d_{r,s}(\chi)
              &=\tfrac12\operatorname{Cov}_t
                           (U_{r,0}(\phi),K_{r,0}(\beta_{e_1})^2).
 \end{aligned}                                                       \tag{3}
$$
确实含一热两磁的协方差换到 $R$ 时反号，第二行还用平移和旋转协变。于是由[混合低频 (1)](crossrate.md#结论)及[有质量短距窗口 (1)](../gauge/crossover.md#结论)，在 $s$ 段一致地，
$$
      B_{r,s}(h)\to c_s(\chi) z\quad(L^2),\qquad
      d_{r,s}(\chi)\to d_s(\chi)
           =\frac12\int O_\phi\Phi_{\beta_{e_1}}^2\,d\Lambda_{\sqrt s}.
$$
若 $\chi=\chi_L$ 为在半径 $L$ 内等于一的固定光滑径向帽函数伸长，则
$$
       \lim_{L\to\infty}c_s(\chi_L)=
       \lim_{L\to\infty}d_s(\chi_L)=D(s)
                         \qquad\text{在 }[a,b]\text{ 一致}.
                                                                    \tag{4}
$$
按[线积分的截尾](crossrate.md#确定低频值)可同时取两处极限。剩下均匀磁场下的有向面积，沿根平移不变，$O_\phi$ 的根积分给时长 $u$。单位物理分量的有向面积在时长 $u$ 的闭桥上方差为 $u^2/12$。确实由分部积分可写成 $\int B_2\,dB_3$，其中 $B_2,B_3$ 独立、根在零。条件于 $B_2$，方差为 $\int B_2^2-u^{-1}(\int B_2)^2$，对协方差 $\min(l,l')-ll'/u$ 积分给该值。因此两极限同为
$$
          \frac1{24}\int_0^\infty
               \frac{u^2 e^{-s u/2}}{(2\pi u)^{3/2}}\,du=D(s).
$$

## 空间响应的误差平方

在每个 $x$ 用试探窗 $v_{r,x}=r^{3/2} w_{r,x,z(x)}$，并取 $\chi=\chi_L$。以 $r^{-3}dx\,ds$ 对局部误差平方积分。由 (2) 和 (3) 有
$$
 \begin{aligned}
    &\limsup_{r\downarrow0}
       \int_a^b\int r^{-3}\mathcal A_{r,s}
           (\phi_{r,x};h-v_{r,x},h-v_{r,x})\,dx\,ds\\
    &\hspace{10mm}\le\|z\|_2^2\int_a^b
                       \left[D(s)-2c_s(\chi_L)+d_s(\chi_L)\right]ds.
 \end{aligned}                                                       \tag{5}
$$
首项用了 $\int\phi_{r,x}(y) r^{-3}dx=1$。右侧随 $L\to\infty$ 为零，而将误差平方换成和的平方给有界上极限。取任意共同有界于一的可测窗 $F(s,y)$，在 (5) 的局部热响应中插入 $F$ 再配对误差与和，绝对值由同一两项的平方根之积上控。这是对热变量上非负的矩阵测度用 Cauchy，可先在简单函数上作。因此在总变差意义下，允许以
$$
           \int \phi_{r,x}(y)
                 \mathcal A_{r,s}(dy;w_{r,x,z(x)},w_{r,x,z(x)})
                                                    \,dx\,ds
                                                                    \tag{6}
$$
代替 (1) 的左边，误差在先 $r\to0$ 后 $L\to\infty$ 的上极限为零。

固定 $L$，(6) 在 $s$ 上每层为 $z_i z_j$ 与一族有限矩阵测度的卷积。取 $x=0$ 时两磁槽分别为 $w_{r,0,e_i}$ 和 $w_{r,0,e_j}$，热测度再乘 $\phi_{r,0}$，即所用矩阵测度。它支在半径 $C r$ 内，半正定，总质量为 $d_{r,s}(\chi_L)I_3$。由平移在 $L^1$ 的强连续性及质量界，(6) 与
$$
                    d_s(\chi_L)|z(y)|^2\,dy\,ds
$$
的差在总变差下趋零。再用 (4) 即证 (1)。所有积分均可先用有界支撑及简单函数作，局部矩连续性给所用窗参数的可测性，再由 (2)–(3) 去掉支撑截断。
