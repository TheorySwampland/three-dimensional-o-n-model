# 从贴边形状到整锥的模谱偏移

**研究推导，待复核。** 在三维自由 XY 的 $\beta_\chi$ 取[非零全格距极限 W](../normalization.md)。用[真实内截锥的贴边极限](limit.md)识别[整锥偏移律](../modular/cone.md#只剩一个概率测度)。以下用 $\mu$ 记这份偏移概率，$\rho$ 则专指贴边的有限偶测度。记 $\alpha=2\Delta-1$。此处所取的截锥由**实际局部磁词**生成，未改用所有相切楔形的代数交。

## 结论

令 $D$ 为时空伸缩群的生成元，参数为 $e^{itD}$。在过去锥的全词实闭空间去掉复退化部后，记模群为 $e^{itK}$，参数取 $\delta^{-it/(2\pi)}$。则 $K=-D+W_-$，$W_-$ 与伸缩、平移及连通 Lorentz 群对易。在一次磁空间上，$W_-$ 每个谱投影压缩后是对应的概率 $\mu$ 乘恒等，复退化部用 $\mu(\{\infty\})$ 表示。这是[未来锥的分解](../modular/cone.md#可有复退化部)经实时间反演所得，反幺正使 $D$ 改号，模算子的对数按函数演算搬动，故 $\mu$ 就是该处的同一律。

有如下测度恒等式，在有限实轴上读
$$
      \boxed{\quad
            d\rho(\lambda)=e^{-\pi\lambda}d\mu(\lambda),\qquad
             d\mu(-\lambda)=e^{-2\pi\lambda}d\mu(\lambda).
            \quad}                                                 \tag{1}
$$
特别地，[指定贴边指数窗的向内投影平方极限](edge.md#一枚窗)为
$$
       \ell_\infty=1-\int_{\mathbb R} e^{-\pi\lambda}\,d\mu(\lambda)
        =\mu(\{\infty\})+
                 \int_{\mathbb R}(\cosh(\pi\lambda)-1)\,d\rho(\lambda).
                                                                    \tag{2}
$$
这将单个极限中的复退化与非零有限谱偏移分开。仍未把两份非负数各自压到零。

## 将锥尖移回原点

写 $p=P_v>0,\ k=P_y,\ m$ 为质量，一次向量的范数用
$$
                  \frac{dp}{p}\,dk\,m^{\alpha-1}dm .
$$
记 $G_L=T_u(-L)F_L$，这里对区域表示平移，$F_L=\{0<u<L,\ v<-y^2/(L-u)\}$。它们递增穷尽整个过去锥。用 $\mathcal R_L$ 表 $G_L$ 的[等权图第一槽](../equality/mean.md#两层正差)，在标准部分就是 $(1+\delta_{G_L})^{-1}$。图随实空间递增，故 $\mathcal R_L$ 强趋于过去锥的相应读数。对一次向量 $\xi$，先作
$$
       H_L(s,y,r)=
          \mathcal H_\alpha\!\left[
           \frac1{2\pi}\int_{p>0}p^{-1/2}e^{isp-iky}
                   e^{i L(k^2+m^2)/(4p)}\xi(p,k,m)\,dp\,dk
                        \right](r) ,                              \tag{3}
$$
其中 $\mathcal H_\alpha$ 是[一次半径的酉对合](causal.md#标量的一次坐标)。$H_L$ 所用测度为 $ds\,dy\,r^{\alpha-1}dr$。用 $\mathcal J$ 表在 $r$ 坐标从一次向量嵌入全词重数空间，故 $\mathcal J g=J[e^{\alpha x/2}g(e^x)]$。由[楔形的半轴 Fourier 计算](../coboundary/hardy.md#将两个阈值相减)，对补投影有
$$
       \langle\xi,(1-\mathcal R_L)\xi\rangle
          =\int ds\,dy\,
            \big\|\mathbf1_{\{R^2\ge Ls-y^2\}}\,
                          \mathcal J H_L(s,y,\cdot)\big\|^2 .
                                                                    \tag{4}
$$
确实平移逆向量的相位正是 (3) 中 $L$ 所乘的一项。截锥模平移 $Q/L=p(Y^2+R^2)/L$ 把全图第一槽的半轴条件改为 $s>(y^2+R^2)/L$，取补即得 (4)。$R$ 为真正的全词半径。下文 $r$ 只作一次的径向坐标。

## 一个强收敛的换元

将 $s$ 的主相位平移，置
$$
      H_L^*(\lambda,Y,q)
         = L^\Delta H_L\big(\lambda+L(Y^2+q^2),LY,Lq\big) .
$$
则在 $d\lambda\,dY\,q^{\alpha-1}dq$ 的 $L^2$ 中，
$$
 \begin{aligned}
          H_L^*&\longrightarrow H^*,\\
          H^*(\lambda,Y,q)&=
           \frac{e^{i\pi\Delta/2}}{\sqrt{2\pi}}
                         \int_0^\infty e^{i\lambda p} f(p,Y,q)\,dp,\\
          f(p,Y,q)&=2^\Delta p^{\alpha/2}
                                       \xi(p,2pY,2p q) .
 \end{aligned}                                                     \tag{5}
$$
左右两张图对 $\xi$ 都等距。左侧由 (3) 的两次 Fourier 变换和酉对合直接得到，右侧用 $k=2pY,\ m=2p q$，故 $dp\,dY\,q^{\alpha-1}dq$ 下的 $f$ 也与 $\xi$ 等范数。

验证 (5) 可先取 $\xi$ 为 $p$ 上远离零的光滑紧支函数乘 $e^{-a(k-k_0)^2-bm^2}$，$a,b>0$。这些函数张满稠密子空间。对 $k$ 作归一 Fourier 积分，配方给出在任一固定紧片上的主项
$$
             (2p/L)^{1/2} e^{i\pi/4-i LpY^2} e^{-a(2pY-k_0)^2}.
$$
具体地，二次系数为 $a-iL/(4p)$，线性系数为 $2ak_0-i L Y$。平方根按正实部取支。对 $m$ 的酉对合给出
$$
         (2c)^{-\alpha/2}e^{-L^2q^2/(4c)},\qquad c=b-iL/(4p),
$$
主项为 $(2p/L)^{\alpha/2}e^{i\pi\alpha/4-i Lp q^2}e^{-b(2p q)^2}$。高斯上的酉对合公式在右半平面由全纯性成立。两项相乘，再乘 $L^\Delta p^{-1/2}e^{isp}$，余项在紧片为 $O(L^{-1})$，得到 (5) 的局部收敛。等距给全局弱收敛和范数相等，因而强收敛，去掉输入限制。

## 图补只读一次半径的外侧

(4) 中 $Ls-y^2\le0$ 的贡献在 (5) 的坐标中为 $\lambda\le-Lq^2$ 的平方积分，故趋零。余下固定
$$
                 y=LY,\quad s=L(Y^2+q^2),\quad q>0 .
$$
阈值为 $R=Lq$。由[同阈值谱序 (1)](causal.md#三种半径)，在投影 $R\ge Lq$ 后，输入中 $r<Lq$ 的全部部分可先删去。然后在一次坐标用 $r=Lq\,e^{x/L}$，$x>0$。将全词和一次同时伸缩，把谱阈值恢复到一，对应输入恰为[归一贴边窗](limit.md#整个半轴的极限)。具体令
$$
          g_L(Y,q,x)=\sqrt2\,q\,e^{\alpha x/(2L)}
                H_L^*\!\left(Lq^2(1-e^{2x/L}),Y,q e^{x/L}\right).
$$
则 (4) 等于
$$
        \int dY\,q^{\alpha-1}dq\
            \left\|\mathbf1_{[1,\infty)}(R)
                         J D_L\, g_L(Y,q,\cdot)\right\|^2+o(1).     \tag{6}
$$
确实 $ds\,dy=2 L^2q\,dq\,dY$，$r^{\alpha-1}dr=L^{\alpha-1}q^\alpha e^{\alpha x/L}dx$，另有 $L^{-2\Delta}$，合起来正给所写系数。

在 $dY\,q^{\alpha-1}dq\,dx$ 的 $L^2$ 上有
$$
                   g_L\longrightarrow
             g(Y,q,x)=\sqrt2\,q H^*(-2q^2 x,Y,q).
$$
从 $H_L^*$ 到 $g_L$ 的线性映射由刚才的 Jacobian 是收缩。固定 $H^*$ 时先取光滑紧支，$q$ 远离零，便有局部收敛。变换后的范数平方等于在 $-Lq^2<\lambda<0$ 上原函数的平方积分，趋于极限变换的范数平方。故先有固定输入的全局强收敛，再由 (5) 和收缩性即得断言。

于是 (6) 可换为 $g$ 并用[贴边乘子 (1)](limit.md#整个半轴的极限)。对每组 $Y,q$，从 $H^*(-x,Y,q)$ 到 $g$ 只作半轴上的酉伸缩，Mellin 模平方不改。因而极限为
$$
                \int dY\,q^{\alpha-1}dq\int_{\mathbb R}
                      W(\tau)|\mathcal M_x H^*(-\,\cdot\,,Y,q)(\tau)|^2
                                                                          \,d\tau .
                                                                    \tag{7}
$$

## 两份测度的比较

对 $p>0$ 的 $f$ 作 Mellin 变换，频率记作 $\gamma$。这恰是物理伸缩 $D$ 的谱变量，因为在 (5) 坐标中伸缩作用为
$$
                  f(p,Y,q)\longmapsto e^{t/2}f(e^t p,Y,q).
$$
由 (5) 的半轴 Fourier 积分，
$$
       \left|\mathcal M_x H^*(-\,\cdot\,,Y,q)(\tau)\right|^2
             =\frac{1}{1+e^{2\pi\tau}}
                       \left|\mathcal M_p f(-\tau,Y,q)\right|^2 .
$$
具体地，乘子除去模一相位是
$(2\pi)^{-1/2}\Gamma(1/2-i\tau)e^{-i\pi(1/2-i\tau)/2}$，可先把积分核换成 $e^{-(\epsilon+i)xp}$，再按[半轴上的谱计算](../coboundary/hardy.md#楔形的半轴-fourier-变换)撤去 $\epsilon$。因此 (7) 在一次的 $D$ 坐标上给出乘子
$$
        \frac{W(-\gamma)}{1+e^{-2\pi\gamma}}
                =\frac{e^{\pi\gamma}}2
                    \int\frac{d\rho(\lambda)}
                                   {\cosh(\pi(\gamma-\lambda))} ,
                                                                    \tag{8}
$$
用了 $\rho$ 为偶。

另一方面，过去锥的图第一槽在标准部分为 $(1+e^{-2\pi K})^{-1}$，在复退化部为恒等。其补在退化部为零，由[偏移律的谱矩形](../modular/cone.md#只剩一个概率测度)，压缩到一次后的乘子为
$$
          \int_{\mathbb R}\frac{d\mu(\lambda)}
                            {1+e^{-2\pi(\gamma-\lambda)}}
             =\frac{e^{\pi\gamma}}2
                  \int_{\mathbb R}\frac{e^{-\pi\lambda}\,d\mu(\lambda)}
                                     {\cosh(\pi(\gamma-\lambda))}.
                                                                    \tag{9}
$$
两式对所有一次向量给出相同配对，故作为 $\gamma$ 的连续函数处处相等。由[偏移的指数矩 (6)](../modular/cone.md#模谱偏移的矩)，(9) 中的加权测度有限。$1/\cosh(\pi\gamma)$ 的 Fourier 变换为处处非零的 $1/\cosh(t/2)$，例如用[指数窗的 Mellin 配对](limit.md#mellin-乘子)即得。故卷积可消去，得到 (1) 第一式，偶性给第二式。最后 $\int \cosh(\pi\lambda)d\rho=1-\mu(\{\infty\})$，连同 $\rho(\mathbb R)=1-\ell_\infty$ 得 (2)。

补充核对详细平衡。对过去锥内一次实窗向量 $\xi$，在全词实空间的标准部分，$K$ 的谱律 $\sigma$ 满足 $d\sigma(-t)=e^{-2\pi t}d\sigma(t)$，由 Tomita 不动点式得到。一次的 $-D$ 谱律 $\sigma_1$ 也满足同一式。又 $\sigma=\sigma_1*\mu|_{\mathbb R}$。乘 $e^{-\pi t}$ 后，前两份谱律均为偶测度且有双向指数矩。卷积两边取 Fourier 变换，$\sigma_1$ 的加权变换在零附近非零，故加权 $\mu$ 的变换在零附近为偶，再由指数矩推到全轴。这独立给出 (1) 第二式。要确定 (1) 第一式，还需要上面的贴边换元。
