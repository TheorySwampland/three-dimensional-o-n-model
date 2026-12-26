# 热磁同时变动时保留零源留数

**研究定理，推导待复核。** 原 GG 齐次处方，物理质量增量 $s$ 为任意实数，三向恒磁源 $H$，写
$$
      p(s,H)=P(s)+G(s,H),\quad
      \sigma(s)=c_e^2w_{s+},\qquad
      \sigma(s-)=\lim_{u\uparrow s}\sigma(u),\qquad c_e=e/(2\pi).
$$
这里 $P$ 是无源热压强，$\sigma(s)$ 是[真实恒源的最佳强凸常数](../guard/equality.md#结论)，非负、不减且右连续。下文不预设 $\sigma(s-)$ 与左真空留数相同。

## 联合支撑式

对任意 $t,s,H,K$ 及 $(r,B)\in\partial p(s,H)$，有
$$
 \boxed{\quad
     p(t,K)\ge p(s,H)+(t-s)r+(K-H)\cdot B
                         +\frac{\sigma(s-)}2 |K-H|^2 .
                     \quad}                                      \tag{1}
$$
若 $t\ge s$，可把系数提高到 $\sigma(s)$。在 $H=0$ 且取 $r=P'_\pm(s)$ 时，对所有 $t$ 均可取相应侧的 $c_e^2 w_{s\pm}$。特别
$$
   \boxed{\qquad G(t,K)\ge\frac{\sigma(s)}2|K|^2-D_+(s,t),\quad
              D_+(s,t)=P(t)-P(s)-(t-s)P'_+(s).
               \qquad}                                             \tag{2}
$$

与[热压强的中点比较](bracket.md#全局比较)相比，(2) 不需要第三个质量，也没有损失热端的二次系数。对密度和平台半宽有
$$
   A(t,b)\le\frac{|b|^2}{2\sigma(s)}+D_+(s,t),\qquad
            \sigma(s)h_*(t)^2\le 2D_+(s,t).
                                                                    \tag{3}
$$
第一式只要求 $\sigma(s)>0$。次梯度是[真实切态的热磁均值](selection.md#导数公式)，故 (1) 对这些均值逐份成立。一个等价的局部表述是，对实数 $a$，在 $s\ge a$，
$$
                      p(s,H)-\tfrac12\sigma(a)|H|^2
                                \quad\text{联合凸}.
$$
这是 (1) 在内部及连续性给出的结论。单独固定每个 $s$ 的磁强凸性不能直接保证这种联合凸性。

## 先固定全部标量模长

在原格有限环面无源真空上，$X$ 为任意实磁通线性读数，$Z$ 为任意只读模长的实线性热场读数。令
$$
              \phi(u,h)=\log E e^{u Z+h X}.
$$
则
$$
     \phi(u,k)\ge\phi(0,h)+u\,\partial_u\phi(0,h)
        +(k-h)\partial_h\phi(0,h)+\tfrac12(k-h)^2 E X^2 .         \tag{4}
$$
确实给定全部模长 $\rho$，置 $L_\rho(h)=\log E[e^{hX}\mid\rho]$，$V_\rho=L_\rho''(0)$。给定模长时反号对称仍在。由[双副本的实源方差下界 (4)](../gauge/duplicate.md#扇区与源)，
$$
    L_\rho(k)-L_\rho(h)
               \ge(k-h)L_\rho'(h)+\tfrac12(k-h)^2 V_\rho .
$$
[和差展开](../gauge/duplicate.md#和差核)在两份固定同一模长时只留余弦对，故可直接用于条件律。把 $\rho$ 的边缘按 $e^{L_\rho(h)}$ 改权归一为 $\pi_h$，对
$$
              \log E_{\pi_h}\exp\{u Z+L_\rho(k)-L_\rho(h)\}
$$
用 Jensen。两项一次读数即为所需的两个偏导。$V_\rho$ 随各模长不增，由[固定模长的磁响应序](../current/strict.md#径向序识别零响应)即得，且 $V_\rho$ 有 Maxwell 上界。实倾斜乘子 $e^{L_\rho(h)}$ 也逐坐标不增，见[条件角配分的单调性](domination.md#先比较压力后选取切态)。于是[径向 FKG](../gauge/limit.md#热场的全律)给 $E_{\pi_h}V_\rho\ge E_{\pi_0}V_\rho=E X^2$。证得 (4)。只在最后一项中用了无源协方差，两个一次项都在真实磁偏置下计算。

## 同一只大球的热磁压力

取某单侧真空 $P^\circ$，质量 $s$，取单位开球 $D$，$V_R=|RD|$。在球内令 $F=e_\theta$ 为绕固定轴的单位圆周切向，在球外置零。轴线可任意定义。$F$ 无散且 $\|F\|_2^2=|D|$。用
$$
          X_R=J(F(\cdot/R)),\qquad Z_R=-T(\mathbf1_{RD})/(2e)
$$
代入 (4)，可先在固定 $R$ 取连续极限。原真空的[局部热场与磁通指数界](../gauge/thermal.md#结论)给矩及真实改权导数传递。粗糙窗先作有界光滑逼近，磁用 $L^2$ 控制，热用有共同上界及固定紧支的 $L^1$ 逼近。

由[局部平衡的联合压强 (3)](equilibrium.md#磁窗倾斜下的固定物理读数)，取任意固定单位向量 $n$，
$$
    \lim_{R\to\infty}\frac1{V_R}\log E_{P^\circ}
             e^{uZ_R+hX_R}
                    =p(s+u,h n)-P(s).                             \tag{5}
$$
确实在球内用质量 $s+u$ 和磁源 $h e_\theta$，按逐点共轭给上界。下界在球内取同一标量磁次梯度乘 $e_\theta$，球外置零，已有全空间无散性。为使粗糙窗适用，可先取轴对称平滑切口，磁系数只读半径和轴上的坐标，相应的同向逐点极值仍无散。也可直接在 (5) 两侧以平滑窗逼近。
取上、下界时每体积对数矩的差由凸性控制。具体先用 Hölder，给原测试乘 $1+\eta$，测试差乘 $(1+\eta)/\eta$。固定 $\eta>0$，过渡层的每体积代价由真空热压强界和磁通次高斯界趋零。主测试的缩放误差为 $O(\eta)$，因为固定倍数内每体积对数矩有共同上下界，故可再送 $\eta$ 趋零。

由[无源长波谱](../current/coulomb.md#结论)及横向性，
$$
                  \lim_R V_R^{-1} E_{P^\circ}X_R^2
                                  =c_e^2 w_{s\pm} .
$$
这一极限首先在已定的连续真空中取，不曾用环面零模的方差收敛。若 $(s,h)$ 是 $(t,k)\mapsto p(t,kn)$ 的可微点，(5) 和凸差商夹逼给一次项的极限。因此 (4) 除以体积后传递为带系数 $\sigma(s)$ 的 (1)，先用右侧真空，且目标源取同轴的任意 $kn$。若 $h=0$，两个一次项不用可微性，按原真空均值直接读取，得所述的端点选择及 (2)。

## 全部方向与折点

在 $h=|H|>0$ 处，径向可微性和质量可微性给 $p$ 的全梯度 $(r,b n)$，$n=H/h$。有 $b\ge\sigma(s)h$，由[磁强凸性](../guard/equality.md#结论)即得。把同轴结论中的目标取为 $|K|n$ 后，换回任意 $K$ 只会将右端减少
$$
                 (b-\sigma(s)h)(|K|-n\cdot K)\ge0 .
$$
因此上述可微点的支撑式对所有目标成立。

令 $x=(s,H)$，$y=(t,K)$。取 $x_j=x+\epsilon_j(y-x)+o(\epsilon_j)$ 为联合可微点，其中 $\epsilon_j\downarrow0$，并可要求磁分量非零。因为有限凸函数几乎处处可微，这样的点可取。若 $t=s$，还可要求它们的质量稍大于 $s$。取子列使梯度收敛到 $\xi$。由次梯度的闭图及单调性，
$$
        \xi\in\partial p(x),\qquad
        \xi\cdot(y-x)=\max_{\zeta\in\partial p(x)}
                                      \zeta\cdot(y-x).
$$
前述可微点的结论取极限时，二次系数在 $t\ge s$ 为 $\sigma(s)$，在 $t<s$ 为 $\sigma(s-)$。用上式把所取梯度换成任一次梯度即证 (1)。最后由 (2) 对 $K$ 取共轭，或取 $|K|=h_*(t)$，得 (3)。
