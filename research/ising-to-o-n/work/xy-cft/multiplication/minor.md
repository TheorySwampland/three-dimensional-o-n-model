# 固定个数的坐标改值控制外微分商范数

**有限维定理，研究推导待复核。** 改进[凸输运主子式](../witten/minor.md)的费用。对 $j$ 次主子式，在 $1<p<j/(j-1)$ 以内无需扰动输运，也不付外微分的上确界。利用高斯旋转时的每个坐标切片仍有正方差，主子式在该片上的总量可以用体积支付。这里 $j=4$ 适用于共形试验，$j=5$ 适用于[弱矩的极点积分](weak.md)。

## 有限表

给 $2\le j\le n$，在 $\mathbb R^n$ 上取 $Y=X+Z$，其中 $|X_i|\le a\le1$，$Z$ 为独立标准高斯，$a>0$。其律为 $\mu$。用[高斯到真实报告的凸输运](../exit/monge.md#收缩及其逆) $G$，$F=G^{-1}$。所用性质是 $G$ 光滑、$DG\succeq I$，$F$ 收缩，$|G_i(z)-z_i|\le a$，最后一项见[逐坐标位移 (2)](../witten/minor.md#逐坐标位移)。以 $\gamma$ 表标准高斯律。令
$$
       \rho_k(G(z))=\sum_{|I|=k}\det (DG(z))_{II},
                     \qquad k=j-1,j.
$$
对 $\omega$ 为光滑紧支的 $(j-1)$ 形式，或其本身和外微分均有界，有
$$
 \boxed{\quad
    \inf_{\eta\in C_c^\infty\Omega^{j-2}}
                   \|\omega-d\eta\|_{p,\mu}
       \le C_{j,p}\left(\binom nj\right)^{1-1/p}
                            \|d\omega\|_{p,\rho_j\mu},
            \qquad 1<p<j/(j-1).
       \quad}                                                       \tag{1}
$$
更精确地可取 $\eta$ 的 $L^p$ 图极限，满足
$$
         \|\eta\|_{p,\mu}\le
            C_{j,p}\left(\binom n{j-1}\right)^{1-1/p}
                                        \|\omega\|_{p,\rho_{j-1}\mu}.
$$
以 $|I|=j$ 均匀选取坐标，在[真实坐标改值](../witten/four.md#四元条件换元)中改为 $j$ 枚。即取独立均匀 $\xi\in[-3a,3a]^j$，令 $Y^\circ_I=Y_I+\xi$，$F_{I^c}(Y^\circ)=F_{I^c}(Y)$。则
$$
 \boxed{\qquad
         \inf_\eta\|\omega-d\eta\|_{p,\mu}
                   \le C_{j,p}\binom nj\|d\omega\|_{p,\mathcal L(Y^\circ)} .
       \qquad}                                                     \tag{2}
$$
确实所引条件换元给 $\rho_j\mu\le C_j\binom nj\,\mathcal L(Y^\circ)$，同一证明把四维正方体换成 $j$ 维即可。固定 $z_{I^c}$ 后 $z_I\mapsto G_I(z)$ 强单调且满射，故改值有唯一解。

## 正方差的主子式估计

记 $U_k(z)=\rho_k(G(z))$。对任意固定 $z$、$0<s\le1$ 及独立标准高斯 $Z'$，
$$
                  E_{Z'}U_k(z+s Z')
                      \le C_k\binom nk(1+a/s)^k .                  \tag{3}
$$
只看一份 $I$，固定其余坐标。将 $I$ 空间按边长 $s$ 分成以 $z_I+s l$ 为中心的小盒，$l\in\mathbb Z^k$。在每小盒上，$\det(DG)_{II}$ 的 Lebesgue 积分就是该片经 $G_I$ 所得像的体积。像在同心边长 $s+2a$ 的盒中。小盒上高斯密度至多 $C_k s^{-k}e^{-c|l|^2}$，求和后得 (3)。此界不需对 $DG$ 取任何高阶矩。特别地 $U_k$ 在标准高斯下可积。

## 速度留在幂内

令 $z_\theta=c z+s Z'$，$v_\theta=-s z+c Z'$，$c=\cos\theta,s=\sin\theta$。用[旋转同伦](../isolation/transport.md#宽高斯和旋转同伦)
$$
            H_k f(z)=-\int_0^{\pi/2} c^{\,k-1}
                       E_{Z'}\iota_{v_\theta} f(z_\theta)\,d\theta.
$$
$DG$ 正定，故对任意 $k$ 形式 $\alpha$ 有 $|G^*\alpha|\le U_k|\alpha\circ G|$。在下式中 $v_\theta$ 与 $z_\theta$ 只在同时平均 $z$ 和 $Z'$ 后才独立。先对 $Z'$ 以 $U_k(z_\theta)$ 作权用 Hölder，再用 (3)，得到
$$
 \begin{aligned}
  \int\left|E_{Z'}\iota_{v_\theta}(G^*\alpha)(z_\theta)\right|^p\,d\gamma(z)
     &\le\left[C_k\binom nk(1+a/s)^k\right]^{p-1} \\
     &\quad{}\cdot E_{z,Z'}\left[
        U_k(z_\theta)^{1-p}
                    |\iota_{v_\theta}(G^*\alpha)(z_\theta)|^p\right]\\
     &\le C_k\left[C_k\binom nk(1+a/s)^k\right]^{p-1}
                         \int |\alpha|^p\rho_k\,d\mu .
 \end{aligned}
$$
末步对固定的 $k$ 形式 $V$ 使用 $E_v|\iota_v V|^2=k|V|^2$，$p<2$。Minkowski 后只须积分 $s^{-k(1-1/p)}$，对 $k=j-1,j$ 均可积。故
$$
             \|H_k G^*\alpha\|_{p,\gamma}
                     \le C_{j,p}\left(\binom nk\right)^{1-1/p}
                                      \|\alpha\|_{p,\rho_k\mu}.      \tag{4}
$$

对 $G^*\omega$ 用 $dH_{j-1}+H_jd=I$，再经 $F$ 拉回，以 $DF$ 收缩及 (4) 即得 (1)。说明逼近。$G^*\omega,G^*d\omega$ 在 $L^1(\gamma)$ 中可积，先乘支撑扩大的平滑截断，微分打到截断上的项在同一范数趋零。$H_k$ 在普通 $L^1(\gamma)$ 上有界，仍由旋转后的速度独立取得。故恒等式在分布意义下成立。经光滑微分同胚拉回，所取 $\eta=F^*H_{j-1}G^*\omega$ 和 $d\eta$ 都在 $L^p(\mu)$。先截尾再局部磨光可用紧支光滑形式同时逼近二者，因 $\mu$ 的密度在紧集上光滑且有正常数上下界。这就证明所述商范数结论。
