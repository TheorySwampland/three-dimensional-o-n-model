# 正剂量下远处热核的幂次尾

**条件定理，研究推导待复核。** 取[比热无漏项](../thermal/capacity.md)的前提及记号，$P(t)$ 为单胞减除后的体压强，$Y_t$ 为当温中心化热标。令 $I\Subset(0,\infty)$ 是紧区间。若在稍大的开区间内 $P''$ 局部 Hölder 连续，则存在 $\epsilon>0$ 使
$$
     \boxed{\quad
       \int_{|z|>L}\langle Y_t(0)Y_t(z)\rangle\,d^3z
                       \le C_I L^{-\epsilon}\qquad(t\in I,\ L\ge1).
        \quad}                                                      \tag{1}
$$
特别在[全列热律](law.md)下，由[精确压强放缩](../thermal/scale.md#三种可能的压强)对每个正剂量紧区间都可使用。**不需先知真实质量为正。** 同时有
$$
            \limsup_R h_{b_R(t)}(LR)/p_R
                        \le C_I L^{-3/2-\epsilon/2} .               \tag{2}
$$
这里 $t$ 先固定，$R\to\infty$ 后改变 $L$。没有给 $L$ 随 $R$ 任意变化的原格幂界。

## 截断差商与过去的记录

令 $J(s,t)$ 为半径 $s$ 和 $2s$ 间的[热核积分](../thermal/capacity.md#原格及局部极限)，$s=1,2,4,\ldots$。其数值为最大范数环带上 (1) 的积分乘三，方向等价用[实际分离核](../thermal/actual.md#在热态识别分离能量)。取 $\max(3/2,d_0)<d_1<2$，用[自适应温标](../thermal/capacity.md#一点上的自适应温标) $P_s$，记 $A_s=s^3P_s^2$，$\lambda=2d_1-3>0$。由该处的记录下界和定义，
$$
  s^{-d_1}\le P_s,\qquad
  A_s\le C\left[s^{-\lambda}
          +\sum_{r\le s}^{\rm dyad}(r/s)^\lambda J(2r,t)\right].     \tag{3}
$$
这里可从 $P_s$ 的最大项直接回溯到一个 $P_r$ 达到真实预测的尺度，那里 $r^3P_r^2\le C J(2r,t)$。$A_s$ 因而一致有界，因 $P''(t)=\ell(t)+3\sum J(s,t)$ 且局部项有界。

取 $u=\kappa/(s^3P_s)>0$，$\kappa$ 固定足够小。按[真实能量的差商 (8)](../thermal/capacity.md#真实能量的一次差商)，
$$
   \left|\frac{P'(t+u)-P'(t)}{u}
            -\ell(t)-3\sum_{r<s}^{\rm dyad} J(r,t)\right|
                                        \le C_I A_s .
$$
用 $P''$ 的 Hölder 指数 $\theta>0$，注意 $u\le\kappa s^{d_1-3}$。由全部热核无漏项，
$$
      T_s:=\sum_{r\ge s}^{\rm dyad} J(r,t)
              \le C_I(A_s+s^{-\theta(3-d_1)}).                      \tag{4}
$$
若在这里仅用 $P''$ 有界，将得不到可按壳求和的余项。

## 尾和递推

写 $a_k=J(2^k,t)$，$b_k=\sum_{j\ge k}a_j$。在 (4) 以 $s=2^{k-2}$，再用 (3)。取 $\nu=\min(\lambda,\theta(3-d_1))$，$\rho=2^{-\nu}$，即有
$$
       b_k\le C_I c_k,\qquad
       c_k=\rho^k+\sum_{j<k}\rho^{k-1-j}a_j .
$$
对 $k=0,1$ 用统一界调整常数。因 $b_{k+1}=b_k-a_k$ 与 $c_{k+1}=\rho c_k+a_k$，
$$
             b_{k+1}+c_{k+1}
                 \le\left(1-\frac{1-\rho}{C_I+1}\right)(b_k+c_k).
$$
这给 (1)，由 (3) 的几何求和再稍减指数即给二幂处的 (2)。其余半径用[当温单键的向外比较](../thermal/length.md#自由外壁和接线外壁)。

若 $w\ge0$ 光滑紧支在 $I$，还有原格平均版本
$$
     \limsup_R\int w(t)\sum_{s\ge L}^{\rm dyad} J_R(s,t)\,dt
                                        \le C_{I,w}L^{-\epsilon}.
$$
固定 $L$，总和由[强二阶收敛](../thermal/capacity.md#排除无穷远产生的奇异连续项)传递，减去有限个近项即可。没有先逐点交换热导数和格距极限。
