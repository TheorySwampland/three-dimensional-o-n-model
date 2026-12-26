# 从高荷的两个相邻增量判定正场比较

**条件定理，研究推导待复核。** 在三维最近邻零场自由 XY 的 $\beta_\chi$，假设[全格距非零磁极限 W](../normalization.md)和[标准柱曲率界 H](../../os/vector/twist.md)。记 $p_j$ 为[伸缩场同号磁团的主幂](../multiplication/exponent.md)，$\lambda_j$ 为[硬接线的最优一致指数](../smoothing/ladder.md)，$p_0=\lambda_0=0$。定义
$$
             d_j=p_j-p_{j-1},\qquad e_j=p_j-\lambda_j .
$$
这两个指数采用不同的极限。$p_j$ 先送格距再增大倍率，$\lambda_j$ 对全部原格半径统一。下文不假设磁场共形，也不假设原格各阶的幂次存在。

## 结论

有
$$
      0\le d_{j+1}-d_j\le1,\quad
         d_1=\Delta,\quad d_j\longrightarrow\infty,\quad e_j\ge0 .
                                                                    \tag{1}
$$
令 U 为[有限自由环的正场检验](../winding/replace.md)。有以下二择一。

* U 成立。则每个 $e_j=0$。
* U 失效。则每个 $j\ge3$ 均有
  $$
        e_j\ge d_j+d_{j-1}-2\ge2d_j-3.                            \tag{2}
  $$

因而下列每一条件都与 U 等价，
$$
 \boxed{\qquad
     \liminf_{j\to\infty}\frac{e_j}{d_j}<2,\qquad
     \liminf_{n\to\infty}\frac1{p_n}\sum_{j=1}^n e_j<2 .
       \qquad}                                                      \tag{3}
$$
只需一个固定 $j\ge3$ 满足 $e_j<d_j+d_{j-1}-2$ 即可。特别地，若两种指数的差在一列无界的荷数上有界，也已足够。这里没有给出这种上界。

## 平移两格窗宽

写 $a_t^2=G_\infty(0,t e_1)$，$U_t$ 为 $Q_t$ 上的复自旋均值，$\vartheta_h$ 为第一坐标 $h$ 处的反射。沿用[单端和双端的比较](../multiplication/lower.md)，
$$
 L_j(b)=\lim_{t\to\infty} a_t^{-2j}
                 E[U_t^j\,\vartheta_{\lfloor bt\rfloor}\bar U_t^j]
               \asymp_j b^{-2p_j} .
$$
以下只取充分大的整数 $b$。在 $h=bt$ 的反射空间中取两个向量，分别由 $U_t^j$ 和它沿正第一轴平移 $2t$ 给出。两平方范数在极限中除以 $a_t^{2j}$ 分别给 $L_j(b),L_j(b-2)$，内积给 $L_j(b-1)$。后一个等式只用了平移及精确镜距。

对[差荷行列式 (1)](../surface/determinant.md#一次差荷翻转)的 $T,Q$ 取未平移窗与它的镜像，$H,J$ 取平移窗与它的镜像，各出现的 $j$ 个位置都独立平均。右侧每一项有一对 $j-1$ 团及一对 $j+1$ 团。后者两端分别在 $Q_{3t}$ 及其镜像内。按[逐腿换宽 (1)–(2)](../twoleg/width.md)，其荷矩至多为同距原窗的 $j+1$ 阶矩乘常数。常数依赖 $j$，与 $b,t$ 无关。各项同除以 $a_t^{4j}$ 后得到
$$
  0\le L_j(b)L_j(b-2)-L_j(b-1)^2
                  \le C_j L_{j-1}(b)L_{j+1}(b).
$$
令 $l(b)=\log L_j(b)$、$\delta=d_{j+1}-d_j$。除以 $L_j(b-1)^2$ 并用 $\log(1+x)\le x$，
$$
   0\le l(b)-2l(b-1)+l(b-2)\le C_j b^{-2\delta}.
$$
若 $\delta>1$，则一阶差由凸性及 $l(b)=-2p_j\log b+O_j(1)$ 趋零。向无穷求和两次，得一阶差绝对可和，这与 $p_j\ge j\Delta>0$ 矛盾。故 $\delta\le1$。其余 (1) 由[主幂定理](../multiplication/exponent.md#同号方向随镜距的变化)和 $p_j/j\to\infty$ 得到。此处只在同一反射面比较两个平移，未用径向反演。

## 两种磁窗与原格接线

先说明[中性两窗](../screening/neutral.md#结论)的 $P_j(K)$ 满足
$$
                        P_j(K)\asymp_j K^{-p_j}                 \tag{4}
$$
于所有充分大的整数 $K$。在该文的固定 $K$ 极限中可取 $R$ 为 $16K$ 的倍数，置 $t=R/K$。平移第一团至原点后，第二团中心在 $2h e_1$，$h=(3R/4-4t)/2$。将第二窗改为中心相同、半径 $\lfloor\eta h\rfloor$ 的窗，$\eta>0$ 为固定小数。[远磁模板比较](../winding/template.md)给出两向常数，因为每个外窗中均有固定比例的 $j$ 元组相互分离，且与原点的距离均与 $h$ 同阶。$a_h/a_R$ 有两向常数，故所得量与[单端主幂](../multiplication/lower.md)的 $B_j^*(3K/8-2)$ 可比。这就证明 (4)。

若 U 失效，[命中再反向](../screening/neutral.md#结论)给 $P_{j-2}(K)\lesssim_{j,\sigma} K^{2-\sigma}$，任意 $0<\sigma<\lambda_j$。先送 $K$ 至无穷，再送 $\sigma$ 至 $\lambda_j$，即有 $\lambda_j\le p_{j-2}+2$。这给 (2)。同样由[入口避让](../interior/entrance.md)，还有 $\lambda_j\le p_{j-1}+2-\Delta-\kappa$，$j\ge2$，某个固定 $\kappa>0$。

若 U 成立，[两端各换一次 (4)](../wire.md#各换一端)已经适用。该式本身仅用[多座硬盒](../winding/crown.md#从一座硬盒到同一外壳上的多座硬盒)和[同号内端替换](../winding/replace.md#结论)。在这一步之后改用 (4) 的窗比较。具体地，固定大整数 $M$，取外径 $s=Mr$。内窗 $Q_{16r}$，外窗为 $Q_{2s}\setminus Q_{\lfloor s/2\rfloor}$。将外窗换成中心 $2s e_1$、半径 $\lfloor\eta s\rfloor$ 的窗，再以相距仅固定倍率的点单位比较，得
$$
          \limsup_{r\to\infty} W_j(r,Mr)
                   \le C_j B_j^*(M/16)\le C'_j M^{-p_j}.
$$
给定 $\epsilon>0$，先取 $M$ 使常数被 $M^\epsilon$ 吸收并留有余量，再取半径起点。由[逐圈次乘性 (3)](../wire.md#两张角表的共同转角)，固定倍率连续相乘，末端不足一档用一，开头有限档也只损失常数，即得 $\lambda_j\ge p_j-\epsilon$。这证明 U 下的等号。

最后在 (2) 中求和，得 $\sum_{j\le n}e_j\ge2p_n-O(n)$，而 $p_n/n\to\infty$。结合 $d_j\to\infty$ 即为 (3)。这个推论只要求逐个固定荷数的极限，无需对荷数控制各项比较常数。
