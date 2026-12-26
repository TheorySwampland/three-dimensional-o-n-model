# 正交场下逐点的两个方向都保留真实响应

**有限图推导，待复核。** 从[相邻荷比的压缩公式](../../../ising-to-o-n/work/xy-cft/pressure/adjacent.md#任意整数背景)可直接比较一枚格点到两组场的响应。夹角为直角时，即使其中一组对该点的响应任意弱，损失仍只到二倍。以下不使用尺度假设。

## 夹角公式

在任意有限铁磁 XY 图，取两组非负权 $h,w$。第一组固定向量 $(1,0)$，第二组固定向量 $n_\varphi=(\cos\varphi,\sin\varphi)$，$0<\varphi<\pi$。$K_{h+w}$ 表两组都取第一轴时的横向核。任取一点 $x$，写该角下的磁化为
$$
          \langle s_x\rangle_\varphi
                      =A(\varphi)(1,0)+B(\varphi)n_\varphi .
$$
则
$$
 \boxed{\begin{aligned}
       K_{h+w}(x,h)&\le A(\varphi)
                      \le \frac{2}{1+\cos\varphi} K_{h+w}(x,h),\\
       K_{h+w}(x,w)&\le B(\varphi)
                      \le \frac{2}{1+\cos\varphi} K_{h+w}(x,w).
 \end{aligned}}                                                      \tag{1}
$$
允许逐点预给振幅。若 $m_x=\langle X_x\rangle_{h+w}=0$，所涉连通分支上均无有效外场或该点振幅为零，直接成立。

设 $m_x>0$。在所引压缩公式中取无内部荷背景，$z=e^{\mathrm i\varphi}$，$D$ 为 $w$ 端对应的正交投影，$V=I+(z-1)D$。有实单位向量 $e$、正交投影 $\Pi$，$\Pi e=0$，以及
$$
       \langle X_x+\mathrm iY_x\rangle_\varphi/m_x
                   =\|(1-D)d\|^2+z\|Dd\|^2,\qquad
         d-e\in\operatorname{ran}\Pi,\qquad \Pi Vd=0 .
$$
所以 $d=e-(z-1)\Pi Dd$，进而
$$
                  Dd=(I+(z-1)D\Pi D)^{-1}De .
$$
$D\Pi D$ 是正收缩。若 $\nu$ 为它在 $De$ 的谱测度，就有精确表达式
$$
        B(\varphi)=m_x\int_{[0,1]}
            \frac{d\nu(\lambda)}
            {1-2(1-\cos\varphi)\lambda(1-\lambda)} .
$$
在零角将第二分量对 $\varphi$ 微分得 $m_x\nu([0,1])=K_{h+w}(x,w)$。这证明第二行。交换两组再作整体反射即得第一行。尤其分量的上界只用其自身对齐响应，未改用两项之和。

## 抽去横向新场的全部普通桥

在 $X_h+Y_w$ 下按[正交场试验](orthogonal.md#抽取与角代价)抽去全部新场路，以 $p$ 表余振幅。则
$$
 \boxed{\begin{aligned}
       K_{h+w}(x,h)&\le \mathbb E_w m_{p,h}(x)
                                             \le2 K_{h+w}(x,h),\\
       K_{h+w}(x,w)&\le \mathbb E_w K_h^p(x,w)
                                   \le 2 K_{h+w}(x,w)\le 2 K_h(x,w).
 \end{aligned}}                                                      \tag{2}
$$
第一行因在正交试验中一枚 $X_x$ 不能配到新场，抽取后正是当前纵磁化。第二行因一枚 $Y_x$ 必须配到某一新标签，点到新场的指定路可在其余普通桥之后抽取。这两项恰是 $A(\pi/2),B(\pi/2)$。最后用[横向核的逐场比较](../../../ising-to-o-n/work/lee/transverse.md)。

取任意非负 $f$、$w=t f$，可得一条附加预算式
$$
      T-\mathbb E_w T^p
               \le\frac14 h^{\mathsf T}K_{h+w}w
               \le\frac{t}{4}\mathbb E_w m_{p,h}(f)
               \le\frac{t}{2} h^{\mathsf T}K_{h+w}f .
$$
首步为[原角损失](orthogonal.md#抽取与角代价)。这里平均余磁化可用分离端角上的一阶导读取，且它随 $t$ 越大不一定按某个预设幂律下降。
