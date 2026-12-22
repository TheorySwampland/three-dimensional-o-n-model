# 每枚无色圈的局部平方与全部圈恢复的标量场

**研究推导，待复核。** 用[连续无色圈](limit.md)的记号，另假设牛顿核 $G(x)=1/|x|$，二荷余核 $K_0=K-2\alpha^2G^2=0$。令 $X_i$ 为相互独立的原磁高斯场，写
$$
        Q_i=\tfrac\alpha2{:X_i^2:},\qquad H=\sum_{i=1}^N Q_i .
$$
有 $\sum_i b_i Q_i=D_b$ 对任意 $\bar b=0$，按[无余项时的联合律](../frequency/residual.md#等式)可在同一空间实现。具体先按无色圈、颜色取 $D_b$，再按相应条件律取 $X$。结论不依赖这种扩充。

固定实光滑紧支窗 $v$，取非负对称光滑紧支近似单位 $\eta_r$，母窗在零点附近严格正。记
$$
     C_\eta=\int (\eta*\eta)G,\qquad C_{\eta,2}=\int(\eta*\eta)G^2,\qquad
     B_r(F,F')=\frac r{2\alpha C_\eta}
                  \int v(z)(\eta_r*F)(z)(\eta_r*F')(z)\,dz .
$$
对每个 $r>0$ 取
$$
     b_{\gamma\lambda}= B_r(L_\gamma,L_\lambda),\qquad
     S_r=\sum_\gamma b_{\gamma\gamma},\qquad
     d_r=\mathbb E S_r=\frac{N\alpha C_{\eta,2}}{4r C_\eta}\int v .
$$
末式用[二次测度 (2)](limit.md#无色表与独立染色)。则 $0<r\le1$ 有
$$
 \boxed{\quad
   \mathbb E\left[
           \sum_{\gamma\ne\lambda}|b_{\gamma\lambda}|^2
           +\sum_\gamma|b_{\gamma\gamma}-L_\gamma(v)|^2
           +|S_r-d_r-H(v)|^2\right]\le C_v r .
       \quad}                                                       \tag{1}
$$
所以 $H$ 在**给出颜色以前**已由每圈的空间占用表确定。单圈自乘和对全部圈求和时，中心化的方式不同。

## 高斯局部平方的误差

记 $\dot B_r(F,F')=B_r(F,F')-\mathbb E B_r(F,F')$。对固定实列 $a,b$，
$$
   \left\|\dot B_r\left(\sum_i a_i Q_i,\sum_i b_i Q_i\right)
                    -\sum_i a_i b_i Q_i(v)\right\|_2^2
                                                    \le C_{a,b,v}r. \tag{2}
$$
用[局部平方 (2)](../thickness/recovery.md#局部平方)极化。补充其二次项的速度。该项为单根轴 Wick 平方的点分裂平均，各位移 $h,k$ 至多 $C r$，且平均权经 $C_\eta$ 归一为概率。对 $|h|,|k|\le C r$，积分
$$
       \int (v*\check v)(z)
                    [G(z+h)G(z+k)-G(z)^2]\,dz
$$
为 $O_v(r)$，其中 $\check v(z)=v(-z)$。将乘积写为两平方的平均减去差平方的一半。平移平方项只需平移光滑窗，差平方项用
$\int |G(z+h)-G(z+k)|^2dz\le C|h-k|$，由缩放和远处的梯度界得到。每个点分裂二阶内积与无位移内积的误差遂为 $O_v(r)$，得所需的范数平方界。四次项已由同页 $r^2\int_{|z|\le C_v}(r+|z|)^{-4}dz=O_v(r)$ 控制。

## 两种平方的差消去未知的和

先取 $\bar a=0,\ \overline{a^2}=1$。在给定圈表后按颜色展开，
$$
  \dot B_r(D_a,D_a)
    = S_r-d_r+
       \sum_\gamma (a_{\xi_\gamma}^2-1)b_{\gamma\gamma}
         +2\sum_{\gamma<\lambda}
                          a_{\xi_\gamma}a_{\xi_\lambda}b_{\gamma\lambda}.
                                                                    \tag{3}
$$
各和可先截断再在二阶均方还原。固定 $r$ 时，$|b_{\gamma\lambda}|$ 由常数乘 $L_\gamma(v_0)L_\lambda(v_0)$ 上控，$v_0$ 为充分宽的紧支包络；对角绝对可和与非对角平方可和的期望由[圈表高矩](limit.md#同一份编号)控制。对场的截断还可直接用条件独立中心和的四阶界。

取另一实列 $b$，也有 $\bar b=0,\ \overline{b^2}=1$，且 $\overline{ab}=0,\ \overline{(a^2-b^2)^2}>0$。例如将
$(1,-1,0,\dots)$ 和 $(1,1,-2,0,\dots)$ 分别归一。这一步用了 $N\ge3$。用 $a$ 与 $b$ 的 (3) 相减，再减 $D_{a^2-b^2}(v)$，按 (2) 平方范数为 $O_v(r)$。给定圈表，所剩的单编号项和双编号项正交，不同的编号集合也正交。因此同一范数的平方恰好是
$$
 \overline{(a^2-b^2)^2}\,
            \mathbb E\sum_\gamma |b_{\gamma\gamma}-L_\gamma(v)|^2
                   +8\mathbb E\sum_{\gamma<\lambda}
                                       |b_{\gamma\lambda}|^2 .
$$
这给 (1) 前两项。现在在 (3) 中把单编号项换成 $D_{a^2-1}(v)$，去掉双编号项，平方误差为 $O_v(r)$。由 (2)，左端又是 $H(v)+D_{a^2-1}(v)$ 加同阶误差，故得最后一项。这里没有预先要求 $H$ 只看无色资料。

## 只看一种颜色的圈

对任意 $i$，
$$
          \sum_{\xi_\gamma=i} b_{\gamma\gamma}-\frac{d_r}N
                           \ \longrightarrow\ Q_i(v)
                                   \qquad\text{于二阶均方}.          \tag{4}
$$
确实先减去 $S_r/N$ 后，用独立颜色与 (1) 将每个 $b_{\gamma\gamma}$ 换为 $L_\gamma(v)$，代价为 $O_v(\sqrt r)$。余下 $D_{e_i}(v)+(S_r-d_r)/N$ 给出 (4)。特别是各颜色分别读到的场独立。式 (1) 与 (4) 在固定几何尺度列上还可同时对可数稠密窗几乎处处成立。这里没有把每种颜色的整份圈表当作相互独立的点过程。
